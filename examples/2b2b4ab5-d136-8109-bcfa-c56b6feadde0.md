# GASで数量エラーの行番号を残し、注文内容をログに出さない

[教材の説明と前提条件](https://seino-prince.com/book/introduction-to-google-apps-script-automate-workflows-boost-productivity/chapter/2b2b4ab5-d136-81da-9a4f-f50a16e646bb/section/2b2b4ab5-d136-8109-bcfa-c56b6feadde0)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~javascript
/**
 * Return a whole quantity or identify the source row.
 * @param {unknown} value
 * @param {number} sheetRow
 * @return {number}
 */
function readUnits(value, sheetRow) {
  if (!Number.isSafeInteger(value) || value < 0) {
    throw new Error("Invalid units on row " + sheetRow);
  }
  return value;
}
~~~~
