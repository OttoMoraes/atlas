import 'package:atlas_mobile/src/app.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  testWidgets('entrada do Atlas possui campos rotulados', (tester) async {
    final semantics = tester.ensureSemantics();
    await tester.pumpWidget(const AtlasApp());
    expect(find.text('E-mail'), findsOneWidget);
    expect(find.text('Senha'), findsOneWidget);
    semantics.dispose();
  });
}
