# fetchで404がcatchに入らない理由とresponse.okの使い方

[教材の説明と前提条件](https://seino-prince.com/book/nextjs-practical-introduction-developers/chapter/2b1b4ab5-d136-8174-b436-e0452b075794/section/2b1b4ab5-d136-81f5-ac2c-fdf0eef88bdf)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~typescript
/** Read a public text resource, reporting HTTP failures to the caller. */
export async function readNotice(url: URL, signal: AbortSignal): Promise<string> {
  const response = await fetch(url, { signal })
  if (!response.ok) throw new Error('Notice HTTP ' + response.status)
  return response.text()
}
~~~~
