from datetime import timedelta
from django.db.models import Avg, Count
from django.utils import timezone
from goals.models import Goal
from training.models import TrainingSession
from wellbeing.models import WellbeingCheckIn


def week_bounds(today=None):
    today = today or timezone.localdate()
    start = today - timedelta(days=today.weekday())
    return start, start + timedelta(days=6)


def weekly_metrics(user, today=None):
    start, end = week_bounds(today)
    training = TrainingSession.objects.filter(athlete=user, status=TrainingSession.Status.COMPLETED, completed_at__date__range=(start, end))
    wellbeing = WellbeingCheckIn.objects.filter(athlete=user, date__range=(start, end))
    training_aggregate = training.aggregate(completed=Count("id"), minutes=Count("id"), average_rpe=Avg("perceived_exertion"))
    total_minutes = sum(item.duration_minutes or 0 for item in training.only("duration_minutes"))
    wellbeing_aggregate = wellbeing.aggregate(checkins=Count("id"), average_sleep=Avg("sleep_hours"), average_recovery=Avg("recovery"), average_pain=Avg("pain"))
    return {
        "period": {"start": start, "end": end},
        "training": {"completed_sessions": training_aggregate["completed"], "minutes": total_minutes, "average_rpe": round(float(training_aggregate["average_rpe"] or 0), 1)},
        "wellbeing": {"checkins": wellbeing_aggregate["checkins"], "average_sleep_hours": round(float(wellbeing_aggregate["average_sleep"] or 0), 1), "average_recovery": round(float(wellbeing_aggregate["average_recovery"] or 0), 1), "average_pain": round(float(wellbeing_aggregate["average_pain"] or 0), 1)},
        "goals": {"active": Goal.objects.filter(athlete=user, status=Goal.Status.ACTIVE).count(), "completed": Goal.objects.filter(athlete=user, status=Goal.Status.COMPLETED).count()},
    }


def weekly_narrative(metrics):
    completed = metrics["training"]["completed_sessions"]
    checkins = metrics["wellbeing"]["checkins"]
    recovery = metrics["wellbeing"]["average_recovery"]
    if completed == 0:
        return "Ainda não há treinos concluídos nesta semana. Escolha uma sessão possível para começar."
    if checkins == 0:
        return "Você treinou nesta semana. Registre como seu corpo está para entender melhor sua rotina."
    if recovery and recovery <= 2:
        return "Sua recuperação média merece atenção. Considere reduzir o ritmo e priorizar descanso; procure um profissional se houver sintomas preocupantes."
    return "Você está construindo consistência. Continue equilibrando treino e recuperação no seu ritmo."
