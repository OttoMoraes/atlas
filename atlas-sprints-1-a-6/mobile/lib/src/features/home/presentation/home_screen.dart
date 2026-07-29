import 'package:dio/dio.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import '../../../core/network/api_client.dart';
import '../data/dashboard_repository.dart';

final _dashboardProvider = FutureProvider<Map<String, dynamic>>((ref) => DashboardRepository(ApiClient()).load());

class HomeScreen extends ConsumerWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final dashboard = ref.watch(_dashboardProvider);
    return Scaffold(
      appBar: AppBar(title: const Text('Hoje')),
      body: dashboard.when(
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (error, _) => _ErrorState(onRetry: () => ref.invalidate(_dashboardProvider), offline: error is DioException),
        data: (data) => _Dashboard(data: data),
      ),
    );
  }
}

class _Dashboard extends StatelessWidget {
  const _Dashboard({required this.data});
  final Map<String, dynamic> data;

  @override
  Widget build(BuildContext context) {
    final athlete = data['athlete'] as Map<String, dynamic>;
    final goal = data['primary_goal'] as Map<String, dynamic>?;
    final action = data['next_action'] as String;
    return ListView(padding: const EdgeInsets.all(16), children: [
      Text('Olá, ${athlete['display_name']}.', style: Theme.of(context).textTheme.headlineSmall),
      const SizedBox(height: 8),
      Text(action == 'plan_first_training' ? 'Seu primeiro ciclo começa agora.' : 'Vamos construir sua base.'),
      const SizedBox(height: 24),
      if (goal != null) Card(child: Padding(padding: const EdgeInsets.all(16), child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text('Sua meta inicial', style: Theme.of(context).textTheme.titleMedium), const SizedBox(height: 8), Text(goal['title'] as String), const SizedBox(height: 12),
        LinearProgressIndicator(value: (goal['progress_percent'] as num).toDouble() / 100), const SizedBox(height: 8),
        Text('${goal['current_value']} de ${goal['target_value']} ${goal['unit']}'),
      ]))),
      const SizedBox(height: 16),
      Semantics(label: 'Abrir treinos', button: true, child: Card(child: ListTile(onTap: () => context.push('/training'), leading: const Icon(Icons.directions_run_outlined), title: const Text('Treine hoje'), subtitle: const Text('Escolha um foco e registre seu esforço.'), trailing: const Icon(Icons.arrow_forward_ios)))),
      const SizedBox(height: 8),
      Semantics(label: 'Abrir rotina e calendário', button: true, child: Card(child: ListTile(onTap: () => context.push('/calendar'), leading: const Icon(Icons.calendar_month_outlined), title: const Text('Sua rotina'), subtitle: const Text('Faça seu check-in e veja a semana.'), trailing: const Icon(Icons.arrow_forward_ios)))),
      const SizedBox(height: 8),
      Semantics(label: 'Abrir progresso', button: true, child: Card(child: ListTile(onTap: () => context.push('/progress'), leading: const Icon(Icons.insights_outlined), title: const Text('Seu progresso'), subtitle: const Text('Entenda a evolução da sua semana.'), trailing: const Icon(Icons.arrow_forward_ios)))),
    ]);
  }
}

class _ErrorState extends StatelessWidget {
  const _ErrorState({required this.onRetry, required this.offline});
  final VoidCallback onRetry;
  final bool offline;
  @override
  Widget build(BuildContext context) => Center(child: Padding(padding: const EdgeInsets.all(24), child: Column(mainAxisSize: MainAxisSize.min, children: [
    Icon(offline ? Icons.cloud_off_outlined : Icons.error_outline, size: 44), const SizedBox(height: 16),
    Text(offline ? 'Não foi possível carregar sua jornada.' : 'Algo deu errado ao abrir o painel.'), const SizedBox(height: 12),
    FilledButton(onPressed: onRetry, child: const Text('Tentar novamente')),
  ])));
}
