<script lang="ts">
  import CodeEditor from "./CodeEditor.svelte";
  import PyStatus from "./PyStatus.svelte";
  import { loadChallenges } from "../lib/content";
  import { challengeStore } from "../lib/db";
  import { app } from "../lib/state.svelte";
  import { runTests, type ChallengeRun } from "../lib/pyodide";
  import { renderMarkdown } from "../lib/markdown";
  import { debounce } from "../lib/util";
  import type { ChapterMeta, Challenge, ChallengeState, ChallengeAttempt, Difficulty } from "../lib/types";

  interface Props {
    chapter: ChapterMeta;
  }
  let { chapter }: Props = $props();

  let challenges = $state<Challenge[]>([]);
  let code = $state<Record<string, string>>({});
  let history = $state<Record<string, ChallengeAttempt[]>>({});
  let runs = $state<Record<string, ChallengeRun | null>>({});
  let busy = $state<Record<string, boolean>>({});
  let loading = $state(true);
  let selected = $state(0);
  let showSolution = $state<Record<string, boolean>>({});

  const persist = debounce((id: string, s: ChallengeState) => challengeStore.set(id, s), 600);

  function save() {
    persist(chapter.id, { code, history, updatedAt: Date.now() });
  }

  const DIFF_COLORS: Record<Difficulty, string> = {
    Easy: "text-emerald-600",
    Medium: "text-amber-600",
    Hard: "text-rose-600",
  };

  function solved(id: string): boolean {
    const h = history[id];
    const last = h?.[h.length - 1];
    return !!last && last.passed === last.total;
  }

  $effect(() => {
    const ch = chapter;
    loading = true;
    runs = {};
    selected = 0;
    showSolution = {};
    (async () => {
      const [list, saved] = await Promise.all([
        loadChallenges(ch),
        challengeStore.get(ch.id),
      ]);
      if (chapter.id !== ch.id) return;
      challenges = list;
      const initCode: Record<string, string> = {};
      list.forEach((c) => (initCode[c.id] = saved?.code[c.id] ?? c.starter));
      code = initCode;
      history = saved?.history ?? {};
      loading = false;
    })();
  });

  async function run(c: Challenge) {
    busy = { ...busy, [c.id]: true };
    const result = await runTests(code[c.id], c.tests);
    runs = { ...runs, [c.id]: result };
    const passed = result.outcomes.filter((o) => o.passed).length;
    const attempt: ChallengeAttempt = {
      ts: Date.now(),
      passed,
      total: c.tests.length,
      code: code[c.id],
    };
    history = { ...history, [c.id]: [...(history[c.id] ?? []), attempt] };
    save();
    busy = { ...busy, [c.id]: false };

    if (challenges.every((ch) => solved(ch.id))) {
      app.markDone(chapter.id, "challengesDone", true);
    }
  }

  function reset(c: Challenge) {
    code = { ...code, [c.id]: c.starter };
    runs = { ...runs, [c.id]: null };
    save();
  }

  function onEdit(id: string, v: string) {
    code = { ...code, [id]: v };
    save();
  }

  const current = $derived(challenges[selected]);

  // Group problems by sub-topic for the left list, keeping global indices.
  const problemGroups = $derived.by(() => {
    const m = new Map<string, { c: Challenge; i: number }[]>();
    challenges.forEach((c, i) => {
      const t = c.topic ?? "Problems";
      if (!m.has(t)) m.set(t, []);
      m.get(t)!.push({ c, i });
    });
    return [...m.entries()];
  });
</script>

{#if loading}
  <div class="p-6 text-sm text-slate-500">Loading problems…</div>
{:else if !challenges.length}
  <div class="p-6 text-sm text-slate-500">No coding problems for this chapter.</div>
{:else}
  <div class="flex h-full">
    <!-- Problem list -->
    <div class="flex w-64 shrink-0 flex-col border-r border-slate-200 bg-white">
      <div class="border-b border-slate-200 px-4 py-2.5 text-sm font-semibold text-slate-700">
        Problems
        <span class="ml-1 text-xs font-normal text-slate-400">
          ({challenges.filter((c) => solved(c.id)).length}/{challenges.length})
        </span>
      </div>
      <ul class="flex-1 overflow-auto">
        {#each problemGroups as [topic, items] (topic)}
          {#if problemGroups.length > 1 || topic !== "Problems"}
            <li class="bg-slate-50 px-4 py-1.5 text-xs font-semibold uppercase tracking-wide text-slate-400">
              {topic}
            </li>
          {/if}
          {#each items as { c, i } (c.id)}
            <li>
              <button
                class="flex w-full items-center gap-2 border-b border-slate-100 px-4 py-2.5 text-left text-sm hover:bg-slate-50 {selected ===
                i
                  ? 'bg-blue-50'
                  : ''}"
                onclick={() => (selected = i)}
              >
                <span class="w-4 text-center">
                  {#if solved(c.id)}
                    <span class="text-emerald-500">✓</span>
                  {:else}
                    <span class="text-slate-300">○</span>
                  {/if}
                </span>
                <span class="flex-1 truncate text-slate-700">{i + 1}. {c.title}</span>
                {#if c.difficulty}
                  <span class="text-xs {DIFF_COLORS[c.difficulty]}">{c.difficulty}</span>
                {/if}
              </button>
            </li>
          {/each}
        {/each}
      </ul>
    </div>

    {#if current}
      {@const result = runs[current.id]}
      {@const passCount = result?.outcomes.filter((o) => o.passed).length ?? 0}
      {@const attempts = history[current.id] ?? []}
      <!-- Description pane -->
      <div class="flex w-[44%] shrink-0 flex-col overflow-auto border-r border-slate-200 bg-white">
        <div class="px-6 py-5">
          <div class="flex items-center gap-3">
            <h2 class="text-xl font-bold text-slate-800">{selected + 1}. {current.title}</h2>
            {#if current.difficulty}
              <span
                class="rounded-full bg-slate-100 px-2.5 py-0.5 text-xs font-medium {DIFF_COLORS[
                  current.difficulty
                ]}"
              >
                {current.difficulty}
              </span>
            {/if}
            {#if solved(current.id)}
              <span class="text-sm text-emerald-600">Solved</span>
            {/if}
          </div>

          <!-- eslint-disable-next-line svelte/no-at-html-tags -->
          <div class="prose-min mt-4 text-slate-700">{@html renderMarkdown(current.description)}</div>

          {#if current.examples?.length}
            <div class="mt-5 space-y-3">
              {#each current.examples as ex, ei}
                <div class="rounded-md border border-slate-200 bg-slate-50 p-3 text-sm">
                  <p class="font-semibold text-slate-600">Example {ei + 1}</p>
                  <p class="mt-1 font-mono text-xs"><span class="text-slate-400">Input:</span> {ex.input}</p>
                  <p class="font-mono text-xs"><span class="text-slate-400">Output:</span> {ex.output}</p>
                  {#if ex.explanation}
                    <p class="mt-1 text-xs text-slate-500">{ex.explanation}</p>
                  {/if}
                </div>
              {/each}
            </div>
          {/if}

          {#if current.constraints?.length}
            <div class="mt-5">
              <p class="text-sm font-semibold text-slate-600">Constraints</p>
              <ul class="prose-min mt-1 list-disc pl-5 text-sm text-slate-600">
                {#each current.constraints as cst}
                  <!-- eslint-disable-next-line svelte/no-at-html-tags -->
                  <li>{@html renderMarkdown(cst)}</li>
                {/each}
              </ul>
            </div>
          {/if}

          {#if current.hints?.length}
            <details class="mt-5 text-sm">
              <summary class="cursor-pointer font-semibold text-slate-600">Hints</summary>
              <ul class="mt-1 list-disc pl-5 text-slate-600">
                {#each current.hints as h}
                  <li>{h}</li>
                {/each}
              </ul>
            </details>
          {/if}
        </div>
      </div>

      <!-- Editor + console pane -->
      <div class="flex min-w-0 flex-1 flex-col bg-slate-50">
        <div class="flex items-center gap-3 border-b border-slate-200 bg-white px-4 py-2">
          <PyStatus />
          <span class="ml-auto text-xs text-slate-400">{attempts.length} submission(s)</span>
        </div>

        <div class="min-h-0 flex-1 overflow-auto p-3">
          {#key current.id}
            <CodeEditor
              value={code[current.id]}
              language="python"
              height={320}
              onChange={(v) => onEdit(current.id, v)}
            />
          {/key}

          <div class="mt-3 flex items-center gap-2">
            <button
              class="rounded bg-emerald-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-emerald-700 disabled:opacity-50"
              onclick={() => run(current)}
              disabled={busy[current.id]}
            >
              {busy[current.id] ? "Running…" : "Run & Submit"}
            </button>
            <button
              class="rounded border border-slate-300 bg-white px-3 py-1.5 text-sm hover:bg-slate-50"
              onclick={() => reset(current)}
            >
              Reset
            </button>
            {#if current.solution}
              <button
                class="ml-auto rounded border border-slate-300 bg-white px-3 py-1.5 text-sm text-slate-600 hover:bg-slate-50"
                onclick={() =>
                  (showSolution = { ...showSolution, [current.id]: !showSolution[current.id] })}
              >
                {showSolution[current.id] ? "Hide solution" : "Show solution"}
              </button>
            {/if}
          </div>

          <!-- Test console -->
          <div class="mt-3 rounded-md border border-slate-200 bg-white">
            <div class="border-b border-slate-100 px-3 py-1.5 text-xs font-semibold text-slate-500">
              Test Results
            </div>
            <div class="p-3 text-sm">
              {#if !result}
                <p class="text-slate-400">Run your code to see results.</p>
              {:else if result.setupError}
                <pre class="whitespace-pre-wrap rounded bg-rose-50 p-2 text-xs text-rose-700">{result.setupError}</pre>
              {:else}
                <p
                  class="mb-2 font-medium {passCount === current.tests.length
                    ? 'text-emerald-600'
                    : 'text-rose-600'}"
                >
                  {passCount === current.tests.length ? "Accepted" : "Wrong Answer"} — {passCount}/{current
                    .tests.length} tests passed
                </p>
                <div class="space-y-1">
                  {#each current.tests as t, ti}
                    {@const o = result.outcomes[ti]}
                    <div class="flex items-start gap-2 text-xs">
                      <span class={o.passed ? "text-emerald-600" : "text-rose-500"}>
                        {o.passed ? "✓" : "✗"}
                      </span>
                      <span class="text-slate-600">
                        {t.hidden ? (o.passed ? "Hidden test" : "Hidden test failed") : t.expected}
                        {#if o.error}<span class="text-rose-500"> — {o.error}</span>{/if}
                      </span>
                    </div>
                  {/each}
                </div>
              {/if}
            </div>
          </div>

          <!-- Reference solution (revealed on demand) -->
          {#if current.solution && showSolution[current.id]}
            <div class="mt-3 rounded-md border border-slate-200 bg-white">
              <div class="flex items-center border-b border-slate-100 px-3 py-1.5">
                <span class="text-xs font-semibold text-slate-500">Reference Solution</span>
                <button
                  class="ml-auto rounded border border-slate-300 px-2 py-0.5 text-xs text-slate-600 hover:bg-slate-50"
                  onclick={() => onEdit(current.id, current.solution!)}
                >
                  Load into editor
                </button>
              </div>
              <pre class="overflow-x-auto p-3 text-xs leading-relaxed text-slate-800"><code
                  >{current.solution}</code
                ></pre>
            </div>
          {/if}
        </div>
      </div>
    {/if}
  </div>
{/if}
