import 'package:dio/dio.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import '../../../core/network/api_client.dart';

class AuthRepository {
  AuthRepository(this._client, [FlutterSecureStorage? storage]) : _storage = storage ?? const FlutterSecureStorage() {
    _client.attachAuthentication();
  }
  final ApiClient _client;
  final FlutterSecureStorage _storage;

  Future<void> register({required String email, required String password, required String name}) async {
    await _client.dio.post('auth/register/', data: {'email': email, 'password': password, 'display_name': name, 'accepted_terms': true, 'accepted_privacy': true});
  }

  Future<void> login(String email, String password) async {
    final response = await _client.dio.post<Map<String, dynamic>>('auth/token/', data: {'email': email, 'password': password});
    final data = response.data!;
    await _storage.write(key: 'atlas_access_token', value: data['access'] as String);
    await _storage.write(key: 'atlas_refresh_token', value: data['refresh'] as String);
  }
}
