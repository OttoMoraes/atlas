import 'package:dio/dio.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../data/insights_repository.dart';
import '../../../core/network/api_client.dart';

final _insightsProvider = FutureProvider<Map<String, dynamic>>((ref) => InsightsRepository(ApiClient()).overview());

class ProgressScreen extends ConsumerWidget {
  const ProgressScreen({super.key});
  Future<void> _export(BuildContext context) async {
    try {
      final archive = await InsightsRepository(ApiClient()).exportData();
      if (context.mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Seus dados foram preparados (${(archive['training_sessions'] as List).length} treinos e ${(archive['wellbeing_checkins'] as List).length} check-ins). O download será conectado ao armazenamento seguro em uma próxima entrega.')));
    } on DioException { if (context.mounted) ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Não foi possível preparar a exportação agora.'))); }
  }
  @override
  Widget build(BuildContext context, WidgetRef ref) => Scaffold(appBar: AppBar(title: const Text('Seu progresso'), actions: [IconButton(onPressed: () => _export(context), tooltip: 'Exportar meus dados', icon: const Icon(Icons.download_outlined))]), body: ref.watch(_insightsProvider).when(loading: () => const Center(child: CircularProgressIndicator()), error: (_, __) => Center(child: FilledButton(onPressed: () => ref.invalidate(_insightsProvider), child: const Text('Tentar novamente'))), data: (data) {
    final metrics = data['metrics'] as Map<String, dynamic>;
    final training = metrics['training'] as Map<String, dynamic>;
    final wellbeing = metrics['wellbeing'] as Map<String, dynamic>;
    final goals = metrics['goals'] as Map<String, dynamic>;
    return ListView(padding: const EdgeInsets.all(16), children: [
      Text('Sua evolução, no seu ritmo.', style: Theme.of(context).textTheme.headlineSmall), const SizedBox(height: 8), Text(data['message'] as String), const SizedBox(height: 20),
      _MetricCard(label: 'Treinos concluídos', value: '${training['completed_sessions']}', detail: '${training['minutes']} minutos nesta semana', icon: Icons.directions_run_outlined),
      _MetricCard(label: 'Esforço médio', value: '${training['average_rpe']}/10', detail: 'Percepção de esforço nas sessões', icon: Icons.speed_outlined),
      _MetricCard(label: 'Recuperação média', value: '${wellbeing['average_recovery']}/5', detail: '${wellbeing['checkins']} check-ins registrados', icon: Icons.favorite_outline),
      _MetricCard(label: 'Sono médio', value: '${wellbeing['average_sleep_hours']} h', detail: 'Baseado nos seus check-ins', icon: Icons.bedtime_outlined),
      _MetricCard(label: 'Metas', value: '${goals['active']} ativas', detail: '${goals['completed']} concluídas no seu histórico', icon: Icons.flag_outlined),
      const SizedBox(height: 12), const Text('Estes dados descrevem sua rotina e não constituem avaliação médica.', textAlign: TextAlign.center),
    ]);
  }));
}

class _MetricCard extends StatelessWidget { const _MetricCard({required this.label, required this.value, required this.detail, required this.icon}); final String label, value, detail; final IconData icon; @override Widget build(BuildContext context) => Card(child: ListTile(leading: Icon(icon), title: Text(label), trailing: Text(value, style: Theme.of(context).textTheme.titleMedium), subtitle: Text(detail))); }
