import 'package:dio/dio.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import '../data/routine_repository.dart';
import '../../../core/network/api_client.dart';

class CheckInScreen extends ConsumerStatefulWidget { const CheckInScreen({super.key}); @override ConsumerState<CheckInScreen> createState() => _CheckInScreenState(); }
class _CheckInScreenState extends ConsumerState<CheckInScreen> {
  double _sleep = 8, _recovery = 3, _pain = 0, _mood = 3; bool _saving = false;
  final _notes = TextEditingController();
  @override void dispose() { _notes.dispose(); super.dispose(); }
  Future<void> _save() async { setState(() => _saving = true); try { await RoutineRepository(ApiClient()).checkIn(sleepHours: _sleep, recovery: _recovery.round(), pain: _pain.round(), mood: _mood.round(), notes: _notes.text.trim()); if (mounted) context.go('/calendar'); } on DioException { if (mounted) ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Não foi possível salvar o check-in.'))); } finally { if (mounted) setState(() => _saving = false); } }
  @override Widget build(BuildContext context) => Scaffold(appBar: AppBar(title: const Text('Como você está hoje?')), body: ListView(padding: const EdgeInsets.all(24), children: [
    _Slider(label: 'Horas de sono', value: _sleep, min: 0, max: 12, divisions: 24, text: '${_sleep.toStringAsFixed(1)} h', onChanged: (v) => setState(() => _sleep = v)),
    _Slider(label: 'Recuperação', value: _recovery, min: 1, max: 5, divisions: 4, text: '${_recovery.round()}/5', onChanged: (v) => setState(() => _recovery = v)),
    _Slider(label: 'Dor', value: _pain, min: 0, max: 10, divisions: 10, text: '${_pain.round()}/10', onChanged: (v) => setState(() => _pain = v)),
    _Slider(label: 'Humor', value: _mood, min: 1, max: 5, divisions: 4, text: '${_mood.round()}/5', onChanged: (v) => setState(() => _mood = v)),
    TextField(controller: _notes, maxLines: 3, maxLength: 1000, decoration: const InputDecoration(labelText: 'Observações (opcional)')), const SizedBox(height: 8),
    if (_pain >= 7 || _recovery <= 1) const Text('Seu check-in indica que vale reduzir o ritmo e considerar falar com um profissional de saúde se houver sintomas preocupantes.'), const SizedBox(height: 16),
    FilledButton(onPressed: _saving ? null : _save, child: Text(_saving ? 'Salvando...' : 'Salvar check-in')),
  ]));
}
class _Slider extends StatelessWidget { const _Slider({required this.label, required this.value, required this.min, required this.max, required this.divisions, required this.text, required this.onChanged}); final String label, text; final double value, min, max; final int divisions; final ValueChanged<double> onChanged; @override Widget build(BuildContext context) => Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Text('$label: $text', style: Theme.of(context).textTheme.titleMedium), Slider(value: value, min: min, max: max, divisions: divisions, label: text, onChanged: onChanged), const SizedBox(height: 12)]); }
