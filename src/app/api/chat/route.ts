import { anthropic, DEFAULT_MODEL } from "@/lib/anthropic";
import { createClient } from "@/lib/supabase/server";
import { NextRequest } from "next/server";

export const runtime = "edge";

export async function POST(req: NextRequest) {
  const supabase = await createClient();
  const { data: { user } } = await supabase.auth.getUser();

  if (!user) {
    return new Response("Unauthorized", { status: 401 });
  }

  const { messages, conversationId, model = DEFAULT_MODEL } = await req.json();

  if (!messages || !Array.isArray(messages)) {
    return new Response("Invalid messages", { status: 400 });
  }

  const stream = anthropic.messages.stream({
    model,
    max_tokens: 4096,
    messages,
  });

  const readable = new ReadableStream({
    async start(controller) {
      for await (const chunk of stream) {
        if (
          chunk.type === "content_block_delta" &&
          chunk.delta.type === "text_delta"
        ) {
          controller.enqueue(
            new TextEncoder().encode(`data: ${JSON.stringify({ text: chunk.delta.text })}\n\n`)
          );
        }
      }

      const finalMessage = await stream.finalMessage();

      if (conversationId) {
        const lastUserMessage = messages[messages.length - 1];
        const assistantContent = finalMessage.content[0];

        await supabase.from("messages").insert([
          {
            conversation_id: conversationId,
            role: "user",
            content: lastUserMessage.content,
          },
          {
            conversation_id: conversationId,
            role: "assistant",
            content: assistantContent.type === "text" ? assistantContent.text : "",
            tokens_used: finalMessage.usage.output_tokens,
          },
        ]);

        await supabase
          .from("conversations")
          .update({ updated_at: new Date().toISOString() })
          .eq("id", conversationId);
      }

      controller.enqueue(new TextEncoder().encode("data: [DONE]\n\n"));
      controller.close();
    },
  });

  return new Response(readable, {
    headers: {
      "Content-Type": "text/event-stream",
      "Cache-Control": "no-cache",
      Connection: "keep-alive",
    },
  });
}
