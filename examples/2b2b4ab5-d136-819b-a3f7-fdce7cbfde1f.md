# Riverpodのwatchで件数を表示し、readでカートに追加する

[教材の説明と前提条件](https://seino-prince.com/book/flutter-fundamentals-beautiful-app-development/chapter/2b1b4ab5-d136-813e-8c7d-e2ed97c54cdb/section/2b2b4ab5-d136-819b-a3f7-fdce7cbfde1f)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~dart
import 'package:material_ui/material_ui.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

final cartProvider = NotifierProvider<Cart, int>(Cart.new);

class Cart extends Notifier<int> {
  /// Supply the initial item count for a new provider state.
  @override
  int build() => 0;

  /// Publish the updated count after adding an item.
  void add() => state++;
}

/// Create a practice scope and a control that displays its count.
Widget cartPanel() => ProviderScope(
  child: Consumer(
    builder: (context, ref, child) {
      final count = ref.watch(cartProvider);
      return FilledButton(
        onPressed: () => ref.read(cartProvider.notifier).add(),
        child: Text('Items $count'),
      );
    },
  ),
);
~~~~
