# Nginxをソースからビルドしてモジュールを確認する

[教材の説明と前提条件](https://seino-prince.com/book/mastering-nginx-beginners-guide-web-servers/chapter/2b2b4ab5-d136-81aa-983c-fddd30065981/section/2b2b4ab5-d136-813f-8aec-dcaaccf7c247)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~bash
./configure --help
./configure --prefix="$HOME/notes-nginx" --with-http_ssl_module &&
  make &&
  ./objs/nginx -V
~~~~
