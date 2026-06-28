<script lang="ts">
  import { loadExercises } from "../lib/content";
  import { exerciseStore } from "../lib/db";
  import { app } from "../lib/state.svelte";
  import { renderMarkdown } from "../lib/markdown";
  import type { ChapterMeta, Exercise } from "../lib/types";

  interface Props {
    chapter: ChapterMeta;
  }
  let { chapter }: Props = $props();

  let exercises = $state<Exercise[]>([]);
  let answers = $state<Record<string, string>>({});
  let correct = $state<Record<string, boolean>>({});
  let revealed = $state<Record<string, boolean>>({});
  let loading = $state(true);

  $effect(() => {
    const ch = chapter;
    loading = true;
    revealed = {};
    (async () => {
      const [list, saved] = await Promise.all([
        loadExercises(ch),
        exerciseStore.get(ch.id),
      ]);
      if (chapter.id !== ch.id) return;
      exercises = list;
      answers = saved?.answers ?? {};
      correct = saved?.correct ?? {};
      loading = false;
    })();
  });

  function persist() {
    exerciseStore.set(chapter.id, { answers, correct, updatedAt: Date.now() });
    // Auto-complete once every auto-gradable exercise is correct.
    const gradable = exercises.filter((e) => e.kind !== "short");
    const allRight = gradable.length > 0 && gradable.every((e) => correct[e.id]);
    if (allRight) app.markDone(chapter.id, "exercisesDone", true);
  }

  function check(ex: Exercise) {
    const raw = answers[ex.id] ?? "";
    let ok = false;
    if (ex.kind === "mcq") {
      ok = String(ex.answer) === raw;
    } else if (ex.kind === "fill") {
      const norm = raw.trim().toLowerCase();
      ok = ex.answers.some((a) => a.trim().toLowerCase() === norm);
    }
    correct = { ...correct, [ex.id]: ok };
    revealed = { ...revealed, [ex.id]: true };
    persist();
  }

  function setAnswer(id: string, value: string) {
    answers = { ...answers, [id]: value };
  }

  // Group questions by sub-topic, preserving order and a global question number.
  const groups = $derived.by(() => {
    const m = new Map<string, { ex: Exercise; n: number }[]>();
    exercises.forEach((ex, i) => {
      const t = ex.topic ?? "Questions";
      if (!m.has(t)) m.set(t, []);
      m.get(t)!.push({ ex, n: i + 1 });
    });
    return [...m.entries()];
  });
</script>

<div class="h-full overflow-auto bg-slate-50 px-4 py-6">
  {#if loading}
    <p class="text-sm text-slate-500">Loading exercises…</p>
  {:else if !exercises.length}
    <p class="text-sm text-slate-500">No exercises for this chapter.</p>
  {:else}
    <div class="mx-auto max-w-2xl space-y-8">
      {#each groups as [topic, items] (topic)}
       <section class="space-y-4">
        {#if groups.length > 1 || topic !== "Questions"}
          <h3 class="border-b border-slate-200 pb-1 text-sm font-semibold uppercase tracking-wide text-slate-500">
            {topic}
          </h3>
        {/if}
        {#each items as { ex, n } (ex.id)}
        <div class="rounded-lg border border-slate-200 bg-white p-4">
          <div class="mb-3 flex items-start gap-2">
            <span class="font-semibold text-slate-400">{n}.</span>
            <!-- eslint-disable-next-line svelte/no-at-html-tags -->
            <div class="prose-min flex-1 font-medium text-slate-800">{@html renderMarkdown(ex.prompt)}</div>
            {#if correct[ex.id]}
              <span class="ml-auto text-emerald-600">✓</span>
            {:else if revealed[ex.id] && ex.kind !== "short"}
              <span class="ml-auto text-red-500">✗</span>
            {/if}
          </div>

          {#if ex.kind === "mcq"}
            <div class="space-y-1.5">
              {#each ex.options as opt, oi}
                <label class="flex cursor-pointer items-center gap-2 rounded px-2 py-1 hover:bg-slate-50">
                  <input
                    type="radio"
                    name={ex.id}
                    checked={answers[ex.id] === String(oi)}
                    onchange={() => setAnswer(ex.id, String(oi))}
                  />
                  <span class="text-sm text-slate-700">{opt}</span>
                </label>
              {/each}
            </div>
          {:else if ex.kind === "fill"}
            <input
              type="text"
              class="w-full rounded border border-slate-300 px-3 py-1.5 text-sm"
              placeholder="Type your answer…"
              value={answers[ex.id] ?? ""}
              oninput={(e) => setAnswer(ex.id, e.currentTarget.value)}
            />
          {:else}
            <textarea
              class="w-full rounded border border-slate-300 px-3 py-1.5 text-sm"
              rows="3"
              placeholder="Write your answer…"
              value={answers[ex.id] ?? ""}
              oninput={(e) => setAnswer(ex.id, e.currentTarget.value)}
            ></textarea>
          {/if}

          <div class="mt-3 flex items-center gap-3">
            {#if ex.kind === "short"}
              <button
                class="rounded bg-slate-700 px-3 py-1 text-sm text-white hover:bg-slate-800"
                onclick={() => {
                  revealed = { ...revealed, [ex.id]: true };
                  persist();
                }}
              >
                Show sample answer
              </button>
            {:else}
              <button
                class="rounded bg-blue-600 px-3 py-1 text-sm text-white hover:bg-blue-700"
                onclick={() => check(ex)}
              >
                Check
              </button>
            {/if}
          </div>

          {#if revealed[ex.id]}
            <div class="prose-min mt-3 rounded bg-slate-50 p-3 text-sm text-slate-700">
              {#if ex.kind === "short"}
                <p class="font-medium text-slate-500">Sample answer</p>
                <!-- eslint-disable-next-line svelte/no-at-html-tags -->
                <div>{@html renderMarkdown(ex.sample)}</div>
              {:else if ex.explanation}
                <!-- eslint-disable-next-line svelte/no-at-html-tags -->
                <div>{@html renderMarkdown(ex.explanation)}</div>
              {/if}
            </div>
          {/if}
        </div>
        {/each}
       </section>
      {/each}
    </div>
  {/if}
</div>
