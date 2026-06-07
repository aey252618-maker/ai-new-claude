import Anthropic from "@anthropic-ai/sdk";

export const anthropic = new Anthropic({
  apiKey: process.env.ANTHROPIC_API_KEY,
});

export const DEFAULT_MODEL = "claude-sonnet-4-6";

export const AVAILABLE_MODELS = [
  { id: "claude-haiku-4-5-20251001", name: "Claude Haiku 4.5", speed: "fast" },
  { id: "claude-sonnet-4-6", name: "Claude Sonnet 4.6", speed: "balanced" },
  { id: "claude-opus-4-8", name: "Claude Opus 4.8", speed: "powerful" },
] as const;
