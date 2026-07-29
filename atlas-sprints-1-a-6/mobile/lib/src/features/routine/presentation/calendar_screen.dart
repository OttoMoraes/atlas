import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import '../data/routine_repository.dart';
import '../../../core/network/api_client.dart';

final _routineProvider = Provider<RoutineRepository>((_) => RoutineRepository(ApiClient()));
final _calendarProvider = FutureProvider<Map<String, dynamic>>((ref) => ref.read(_routineProvider).calendar());

class CalendarScreen extends ConsumerWidget {
  const CalendarScreen({super.key});
  @override
  Widget build(BuildContext context, WidgetRef ref) => Scaffold(appBar: AppBar(title: const Text('Sua semana'), actions: [IconButton(onPressed: () => context.push('/notification-settings'), icon: const Icon(Icons.notifications_outlined), tooltip: 'Lembretes')]), floatingActionButton: FloatingActionButton.extended(onPressed: () => context.push('/check-in'), icon: const Icon(Icons.favorite_outline), label: const Text('Check-in')), body: ref.watch(_calendarProvider).when(loading: () => const Center(child: CircularProgressIndicator()), error: (_, __) => Center(child: FilledButton(onPressed: () => ref.invalidate(_calendarProvider), child: const Text('Tentar novamente'))), data: (data) => ListView(padding: const EdgeInsets.all(16), children: [
    Text('Uma visão simples da sua rotina.', style: Theme.of(context).textTheme.headlineSmall), const SizedBox(height: 20),
    _Section(title: 'Treinos', icon: Icons.directions_run_outlined, items: (data['training_sessions'] as List<dynamic>).map((item) => '${item['title']} · ${item['status'] == 'completed' ? 'concluído' : 'em andamento'}').toList()),
    _Section(title: 'Bem-estar', icon: Icons.favorite_outline, items: (data['wellbeing_checkins'] as List<dynamic>).map((item) => '${item['date']} · recuperação ${item['recovery']}/5 · dor ${item['pain']}/10').toList()),
    _Section(title: 'Metas com prazo', icon: Icons.flag_outlined, items: (data['goal_deadlines'] as List<dynamic>).map((item) => '${item['title']} · ${item['due_date']}').toList()),
  ])));
}

class _Section extends StatelessWidget {
  const _Section({required this.title, required this.icon, required this.items});
  final String title; final IconData icon; final List<String> items;
  @override
  Widget build(BuildContext context) => Card(child: Padding(padding: const EdgeInsets.all(16), child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Row(children: [Icon(icon), const SizedBox(width: 8), Text(title, style: Theme.of(context).textTheme.titleMedium)]), const SizedBox(height: 12), if (items.isEmpty) const Text('Nada registrado nesta semana.') else ...items.map((item) => Padding(padding: const EdgeInsets.only(bottom: 8), child: Text(item))),])));
}
