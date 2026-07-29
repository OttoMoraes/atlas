import 'dart:async';
import 'package:dio/dio.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import '../../../core/network/api_client.dart';
import '../data/training_repository.dart';

class ActiveSessionScreen extends ConsumerStatefulWidget {
  const ActiveSessionScreen({required this.session, super.key});
  final Map<String, dynamic> session;
  @override
  ConsumerState<ActiveSessionScreen> createState() => _ActiveSessionScreenState();
}

class _ActiveSessionScreenState extends ConsumerState<ActiveSessionScreen> {
  late final Stopwatch _stopwatch;
  Timer? _ticker;
  double _rpe = 5;
  bool _saving = false;
  final _notes = TextEditingController();

  @override
  void initState() { super.initState(); _stopwatch = Stopwatch()..start(); _ticker = Timer.periodic(const Duration(seconds: 1), (_) => setState(() {})); }
  @override
  void dispose() { _ticker?.cancel(); _notes.dispose(); super.dispose(); }

  Future<void> _complete() async {
    final minutes = _stopwatch.elapsed.inMinutes;
    if (minutes < 1) { ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Treine ao menos um minuto antes de concluir.'))); return; }
    setState(() => _saving = true);
    try {
      await TrainingRepository(ApiClient()).complete(id: widget.session['id'] as String, duration: minutes, rpe: _rpe.round(), notes: _notes.text.trim());
      if (mounted) context.go('/training');
    } on DioException { if (mounted) ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Não foi possível concluir o treino.'))); }
      finally { if (mounted) setState(() => _saving = false); }
  }

  @override
  Widget build(BuildContext context) {
    final elapsed = _stopwatch.elapsed;
    final clock = '${elapsed.inMinutes.toString().padLeft(2, '0')}:${(elapsed.inSeconds % 60).toString().padLeft(2, '0')}';
    return Scaffold(appBar: AppBar(title: Text(widget.session['title'] as String), automaticallyImplyLeading: false), body: SafeArea(child: Padding(padding: const EdgeInsets.all(24), child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Semantics(label: 'Tempo de treino decorrido: $clock', liveRegion: true, child: Text(clock, textAlign: TextAlign.center, style: Theme.of(context).textTheme.displayLarge)), const SizedBox(height: 12), const Text('Mantenha o foco no seu ritmo. Você poderá registrar como se sentiu no final.', textAlign: TextAlign.center), const Spacer(),
      Text('Como foi o esforço?', style: Theme.of(context).textTheme.titleMedium), Slider(value: _rpe, min: 1, max: 10, divisions: 9, label: '${_rpe.round()}/10', onChanged: (value) => setState(() => _rpe = value)), Text('${_rpe.round()}/10 · 1 leve, 10 máximo', textAlign: TextAlign.center), const SizedBox(height: 16),
      TextField(controller: _notes, maxLength: 1000, maxLines: 3, decoration: const InputDecoration(labelText: 'Observações (opcional)')), const SizedBox(height: 16),
      FilledButton(onPressed: _saving ? null : _complete, child: Text(_saving ? 'Salvando...' : 'Concluir treino')),
    ])));
  }
}
