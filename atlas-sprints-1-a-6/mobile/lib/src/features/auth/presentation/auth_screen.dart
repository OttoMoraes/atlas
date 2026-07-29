import 'package:dio/dio.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import '../../../core/network/api_client.dart';
import '../data/auth_repository.dart';

final _authRepositoryProvider = Provider<AuthRepository>((_) => AuthRepository(ApiClient()));

class AuthScreen extends ConsumerStatefulWidget {
  const AuthScreen({super.key});
  @override
  ConsumerState<AuthScreen> createState() => _AuthScreenState();
}

class _AuthScreenState extends ConsumerState<AuthScreen> {
  final _formKey = GlobalKey<FormState>();
  final _email = TextEditingController();
  final _password = TextEditingController();
  final _name = TextEditingController();
  bool _registering = false;
  bool _loading = false;
  String? _error;

  @override
  void dispose() { _email.dispose(); _password.dispose(); _name.dispose(); super.dispose(); }

  Future<void> _submit() async {
    if (!_formKey.currentState!.validate()) return;
    setState(() { _loading = true; _error = null; });
    try {
      final repo = ref.read(_authRepositoryProvider);
      if (_registering) await repo.register(email: _email.text.trim(), password: _password.text, name: _name.text.trim());
      await repo.login(_email.text.trim(), _password.text);
      if (mounted) context.go(_registering ? '/onboarding' : '/home');
    } on DioException catch (_) { setState(() => _error = 'Não foi possível entrar agora. Confira os dados e tente novamente.'); }
      finally { if (mounted) setState(() => _loading = false); }
  }

  @override
  Widget build(BuildContext context) => Scaffold(body: SafeArea(child: Center(child: SingleChildScrollView(padding: const EdgeInsets.all(24), child: ConstrainedBox(constraints: const BoxConstraints(maxWidth: 420), child: Form(key: _formKey, child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
    Text('ATLAS', style: Theme.of(context).textTheme.displaySmall?.copyWith(fontWeight: FontWeight.w700, color: Theme.of(context).colorScheme.primary)),
    const SizedBox(height: 8), Text('Construa o atleta que você quer ser.', style: Theme.of(context).textTheme.titleMedium), const SizedBox(height: 32),
    if (_registering) ...[TextFormField(controller: _name, decoration: const InputDecoration(labelText: 'Como podemos chamar você?'), validator: (v) => (v == null || v.trim().length < 2) ? 'Informe seu nome.' : null), const SizedBox(height: 16)],
    TextFormField(controller: _email, decoration: const InputDecoration(labelText: 'E-mail'), keyboardType: TextInputType.emailAddress, validator: (v) => (v == null || !v.contains('@')) ? 'Informe um e-mail válido.' : null), const SizedBox(height: 16),
    TextFormField(controller: _password, decoration: const InputDecoration(labelText: 'Senha'), obscureText: true, validator: (v) => (v == null || v.length < 12) ? 'Use ao menos 12 caracteres.' : null), const SizedBox(height: 12),
    if (_error != null) Text(_error!, style: TextStyle(color: Theme.of(context).colorScheme.error)), const SizedBox(height: 12),
    FilledButton(onPressed: _loading ? null : _submit, child: Text(_loading ? 'Aguarde...' : (_registering ? 'Criar conta' : 'Entrar'))),
    TextButton(onPressed: _loading ? null : () => setState(() => _registering = !_registering), child: Text(_registering ? 'Já tenho uma conta' : 'Criar minha conta')),
    if (_registering) Text('Ao criar a conta, você aceita os Termos de Uso e a Política de Privacidade.', style: Theme.of(context).textTheme.bodySmall),
  ]))))));
}
