import 'package:dio/dio.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import '../../../core/network/api_client.dart';
import '../data/training_repository.dart';

final _trainingRepositoryProvider = Provider<TrainingRepository>((_) => TrainingRepository(ApiClient()));
final _catalogProvider = FutureProvider<List<Map<String, dynamic>>>((ref) => ref.read(_trainingRepositoryProvider).catalog());
final _historyProvider = FutureProvider<List<Map<String, dynamic>>>((ref) => ref.read(_trainingRepositoryProvider).history());

class TrainingScreen extends ConsumerWidget {
  const TrainingScreen({super.key});

  Future<void> _start(BuildContext context, WidgetRef ref, String key) async {
    try {
      final session = await ref.read(_trainingRepositoryProvider).start(key);
      if (context.mounted) context.push('/training/active', extra: session);
    } on DioException {
      if (context.mounted) ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Não foi possível iniciar este treino.')));
    }
  }

  @override
  Widget build(BuildContext context, WidgetRef ref) => Scaffold(appBar: AppBar(title: const Text('Treinar')), body: RefreshIndicator(onRefresh: () async { ref.invalidate(_catalogProvider); ref.invalidate(_historyProvider); }, child: ListView(padding: const EdgeInsets.all(16), children: [
    Text('Escolha seu foco de hoje', style: Theme.of(context).textTheme.headlineSmall), const SizedBox(height: 16),
    ref.watch(_catalogProvider).when(loading: () => const Center(child: Padding(padding: EdgeInsets.all(24), child: CircularProgressIndicator())), error: (_, __) => const Text('Não foi possível carregar o catálogo.'), data: (items) => Column(children: items.map((item) => Card(child: ListTile(contentPadding: const EdgeInsets.all(16), title: Text(item['title'] as String), subtitle: Text('${item['description']}\n${item['duration_minutes']} min · ${item['focus']}'), isThreeLine: true, trailing: FilledButton(onPressed: () => _start(context, ref, item['key'] as String), child: const Text('Iniciar')))).toList())),
    const SizedBox(height: 28), Text('Histórico recente', style: Theme.of(context).textTheme.titleLarge), const SizedBox(height: 8),
    ref.watch(_historyProvider).when(loading: () => const SizedBox.shrink(), error: (_, __) => const Text('Histórico indisponível.'), data: (sessions) => sessions.isEmpty ? const Text('Seu primeiro treino aparecerá aqui.') : Column(children: sessions.take(5).map((item) => ListTile(leading: Icon(item['status'] == 'completed' ? Icons.check_circle_outline : Icons.play_circle_outline), title: Text(item['title'] as String), subtitle: Text(item['status'] == 'completed' ? '${item['duration_minutes']} min · esforço ${item['perceived_exertion']}/10' : 'Em andamento')).toList())),
  ])));
}
