import { Chat } from "@/app/_components";

export default function Home() {
  return (
    <div className="flex min-h-screen flex-col items-center justify-center bg-gradient-to-b from-background to-muted/20 p-4">
      <header className="mb-8 text-center">
        <h1 className="text-3xl font-bold tracking-tight text-foreground sm:text-4xl">
          Pakistan Exports
        </h1>
        <p className="mt-2 text-muted-foreground">
          AI-powered insights into Pakistan&apos;s trade and exports
        </p>
      </header>

      <main className="w-full max-w-2xl">
        <Chat />
      </main>

      <footer className="mt-8 text-center text-sm text-muted-foreground">
        <p>Powered by AI &middot; Data may not be real-time</p>
      </footer>
    </div>
  );
}
