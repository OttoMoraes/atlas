import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../data/routine_repository.dart';
import '../../../core/network/api_client.dart';

final _preferencesProvider = FutureProvider<Map<String, dynamic>>((ref) => RoutineRepository(ApiClient()).preferences());

class NotificationSettingsScreen extends ConsumerWidget {
  const NotificationSettingsScreen({super.key});
  Future<void> _set(WidgetRef ref, Map<String, dynamic> current, String key, bool value) async {
    await RoutineRepository(ApiClient()).updatePreferences({...current, key: value});
    ref.invalidate(_preferencesProvider);
  }
  @override
  Widget build(BuildContext context, WidgetRef ref) => Scaffold(appBar: AppBar(title: const Text('Lembretes')), body: ref.watch(_preferencesProvider).when(loading: () => const Center(child: CircularProgressIndicator()), error: (_, __) => Center(child: FilledButton(onPressed: () => ref.invalidate(_preferencesProvider), child: const Text('Tentar novamente'))), data: (data) => ListView(padding: const EdgeInsets.all(16), children: [
    Text('Você decide o que quer receber.', style: Theme.of(context).textTheme.titleLarge), const SizedBox(height: 8), const Text('Os horários silenciosos padrão são 22h–7h. A entrega de notificações será ativada junto ao serviço de push.'), const SizedBox(height: 16),
    SwitchListTile(value: data['workout_reminders'] as bool, onChanged: (value) => _set(ref, data, 'workout_reminders', value), title: const Text('Lembretes de treino')),
    SwitchListTile(value: data['wellbeing_reminders'] as bool, onChanged: (value) => _set(ref, data, 'wellbeing_reminders', value), title: const Text('Check-in de bem-estar')),
    SwitchListTile(value: data['weekly_summary'] as bool, onChanged: (value) => _set(ref, data, 'weekly_summary', value), title: const Text('Resumo semanal')),
  ])));
}
