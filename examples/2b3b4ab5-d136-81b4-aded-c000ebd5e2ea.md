# stripe.confirmPaymentで銀行から戻った後も元の注文を確認する

[教材の説明と前提条件](https://seino-prince.com/book/stripe-nextjs-developer-guide-payments/chapter/2b3b4ab5-d136-813b-991c-c6413637ca3a/section/2b3b4ab5-d136-81b4-aded-c000ebd5e2ea)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~typescript
"use client";
import { PaymentElement, useElements, useStripe } from "@stripe/react-stripe-js";
import { useState, type FormEvent } from "react";

/** Confirm a PaymentIntent and keep uncertain outcomes pending. */
export default function PaymentForm() {
  const stripe = useStripe();
  const elements = useElements();
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");

  /** Submit mounted fields and let the buyer correct validation errors. */
  async function submit(event: FormEvent<HTMLFormElement>): Promise<void> {
    event.preventDefault();
    if (!stripe || !elements || busy) return;
    setBusy(true);
    setMessage("Checking payment…");
    try {
      const result = await stripe.confirmPayment({
        elements,
        confirmParams: { return_url: location.origin + "/orders/return" },
        redirect: "if_required"
      });
      if (result.error?.type === "validation_error" ||
          result.error?.type === "card_error") {
        setMessage(result.error.message ?? "Check your payment details.");
        setBusy(false);
        return;
      }
      location.assign("/orders/return");
    } catch {
      setMessage("Connection lost. Check your order before trying again.");
    }
  }

  return <form onSubmit={submit}>
    <PaymentElement />
    <button disabled={!stripe || !elements || busy}>Pay</button>
    <p aria-live="polite">{message}</p>
    <a href="/orders/return">Check order status</a>
  </form>;
}
~~~~
