// Placeholder home page for Phase 0. The ask screen arrives in Phase 4.
export default function Home() {
  return (
    <main className="mx-auto flex w-full max-w-2xl flex-1 flex-col justify-center gap-6 px-6 py-16">
      <h1 className="text-4xl font-semibold tracking-tight">
        Mizan <span lang="ar" dir="rtl">ميزان</span>
      </h1>
      <p className="text-lg text-zinc-600 dark:text-zinc-400">
        Checks a situation or a contract against a small, curated set of Egyptian laws, and answers
        only with what those documents support: quoted word for word and cited to the article. When
        the documents don&apos;t cover the question, it says so.
      </p>
      <p className="text-sm text-zinc-500">Status: scaffold (Phase 0). Nothing is indexed yet.</p>
      <p
        role="note"
        className="rounded-md border border-amber-300 bg-amber-50 px-4 py-3 text-sm text-amber-900 dark:border-amber-700 dark:bg-amber-950 dark:text-amber-200"
      >
        This is an automated reading of the documents listed, not legal advice.
      </p>
    </main>
  );
}
