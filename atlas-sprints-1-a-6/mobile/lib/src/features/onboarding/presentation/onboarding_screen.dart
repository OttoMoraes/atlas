import 'package:dio/dio.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import '../../../core/network/api_client.dart';
import '../data/onboarding_repository.dart';

final _onboardingRepositoryProvider = Provider<OnboardingRepository>((_) => OnboardingRepository(ApiClient()));

class OnboardingScreen extends ConsumerStatefulWidget {
  const OnboardingScreen({super.key});
  @override
  ConsumerState<OnboardingScreen> createState() => _OnboardingScreenState();
}

class _OnboardingScreenState extends ConsumerState<OnboardingScreen> {
  String _position = 'midfielder';
  String _experience = 'development';
  String _goal = 'consistency';
  int _availability = 3;
  DateTime? _birthDate;
  bool _loading = false;
  String? _error;

  Future<void> _finish() async {
    if (_birthDate == null) { setState(() => _error = 'Informe sua data de nascimento para continuar.'); return; }
    setState(() { _loading = true; _error = null; });
    try {
      final repo = ref.read(_onboardingRepositoryProvider);
      await repo.completeProfile(position: _position, experience: _experience, availability: _availability, birthDate: _birthDate!);
      await repo.createFirstGoal(type: _goal, title: _goal == 'consistency' ? 'Treinar com constância' : 'Evoluir no futebol', target: _availability * 4);
      if (mounted) context.go('/home');
    } on DioException {
      setState(() => _error = 'Não foi possível salvar sua jornada. Tente novamente.');
    } finally { if (mounted) setState(() => _loading = false); }
  }

  Future<void> _selectBirthDate() async {
    final selected = await showDatePicker(context: context, initialDate: DateTime(2000), firstDate: DateTime(1940), lastDate: DateTime.now());
    if (selected != null) setState(() => _birthDate = selected);
  }

  @override
  Widget build(BuildContext context) => Scaffold(appBar: AppBar(title: const Text('Sua jornada')), body: SafeArea(child: ListView(padding: const EdgeInsets.all(24), children: [
    Text('Vamos criar uma rotina que caiba na sua vida.', style: Theme.of(context).textTheme.headlineSmall), const SizedBox(height: 24),
    OutlinedButton.icon(onPressed: _selectBirthDate, icon: const Icon(Icons.cake_outlined), label: Text(_birthDate == null ? 'Data de nascimento' : '${_birthDate!.day.toString().padLeft(2, '0')}/${_birthDate!.month.toString().padLeft(2, '0')}/${_birthDate!.year}')), const SizedBox(height: 16),
    DropdownButtonFormField(value: _position, decoration: const InputDecoration(labelText: 'Posição principal'), items: const [DropdownMenuItem(value: 'goalkeeper', child: Text('Goleiro')), DropdownMenuItem(value: 'defender', child: Text('Defensor')), DropdownMenuItem(value: 'midfielder', child: Text('Meio-campista')), DropdownMenuItem(value: 'forward', child: Text('Atacante'))], onChanged: (value) => setState(() => _position = value!)), const SizedBox(height: 16),
    DropdownButtonFormField(value: _experience, decoration: const InputDecoration(labelText: 'Momento atual'), items: const [DropdownMenuItem(value: 'beginner', child: Text('Estou começando')), DropdownMenuItem(value: 'development', child: Text('Estou em formação')), DropdownMenuItem(value: 'competitive', child: Text('Compito regularmente'))], onChanged: (value) => setState(() => _experience = value!)), const SizedBox(height: 24),
    Text('Quantos dias por semana você consegue treinar? $_availability'), Slider(value: _availability.toDouble(), min: 1, max: 7, divisions: 6, label: '$_availability dias', onChanged: (value) => setState(() => _availability = value.round())), const SizedBox(height: 16),
    DropdownButtonFormField(value: _goal, decoration: const InputDecoration(labelText: 'Seu primeiro foco'), items: const [DropdownMenuItem(value: 'consistency', child: Text('Criar constância')), DropdownMenuItem(value: 'fitness', child: Text('Melhorar condicionamento')), DropdownMenuItem(value: 'technique', child: Text('Desenvolver técnica')), DropdownMenuItem(value: 'recovery', child: Text('Cuidar da recuperação'))], onChanged: (value) => setState(() => _goal = value!)), const SizedBox(height: 16),
    if (_error != null) Text(_error!, style: TextStyle(color: Theme.of(context).colorScheme.error)),
    FilledButton(onPressed: _loading ? null : _finish, child: Text(_loading ? 'Criando sua jornada...' : 'Começar minha jornada')),
  ])));
}
