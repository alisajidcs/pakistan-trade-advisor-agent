"use client";

import { useState, useCallback } from "react";
import { streamQuery } from "@/lib/api";

export interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
  status?: "thinking" | "streaming" | "complete" | "error";
}

export function useChat() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);

  const sendMessage = useCallback(
    async (content: string) => {
      if (!content.trim() || isLoading) return;

      const userMessage: Message = {
        id: crypto.randomUUID(),
        role: "user",
        content: content.trim(),
        status: "complete",
      };

      const assistantMessage: Message = {
        id: crypto.randomUUID(),
        role: "assistant",
        content: "",
        status: "thinking",
      };

      setMessages((prev) => [...prev, userMessage, assistantMessage]);
      setIsLoading(true);

      try {
        let fullContent = "";

        for await (const chunk of streamQuery(content)) {
          if (chunk.status === "thinking") {
            setMessages((prev) =>
              prev.map((msg) =>
                msg.id === assistantMessage.id
                  ? { ...msg, status: "thinking" }
                  : msg,
              ),
            );
          } else if (chunk.status === "in_progress" && chunk.content) {
            fullContent += chunk.content;
            setMessages((prev) =>
              prev.map((msg) =>
                msg.id === assistantMessage.id
                  ? { ...msg, content: fullContent, status: "streaming" }
                  : msg,
              ),
            );
          } else if (chunk.status === "done") {
            setMessages((prev) =>
              prev.map((msg) =>
                msg.id === assistantMessage.id
                  ? { ...msg, status: "complete" }
                  : msg,
              ),
            );
          } else if (chunk.status === "error") {
            setMessages((prev) =>
              prev.map((msg) =>
                msg.id === assistantMessage.id
                  ? {
                      ...msg,
                      content: chunk.content || "An error occurred",
                      status: "error",
                    }
                  : msg,
              ),
            );
          }
        }
      } catch (error) {
        setMessages((prev) =>
          prev.map((msg) =>
            msg.id === assistantMessage.id
              ? {
                  ...msg,
                  content:
                    error instanceof Error
                      ? error.message
                      : "Failed to get response",
                  status: "error",
                }
              : msg,
          ),
        );
      } finally {
        setIsLoading(false);
      }
    },
    [isLoading],
  );

  const clearMessages = useCallback(() => {
    setMessages([]);
  }, []);

  return {
    messages,
    isLoading,
    sendMessage,
    clearMessages,
  };
}
