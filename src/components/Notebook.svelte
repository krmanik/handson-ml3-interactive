<script lang="ts">
  import { app } from "../lib/state.svelte";
  import type { ChapterMeta } from "../lib/types";

  interface Props {
    chapter: ChapterMeta;
  }
  let { chapter }: Props = $props();

  const REPO = "ageron/handson-ml3";
  const BRANCH = "main";

  // External viewers for the original Jupyter notebook.
  const links = $derived.by(() => {
    const f = chapter.notebookFile;
    if (!f) return null;
    const path = `github/${REPO}/blob/${BRANCH}/${f}`;
    return {
      colab: `https://colab.research.google.com/${path}`,
      github: `https://github.com/${REPO}/blob/${BRANCH}/${f}`,
      nbviewer: `https://nbviewer.org/${path}`,
      file: f,
    };
  });

  const localCopy = $derived(
    chapter.notebook ? `${import.meta.env.BASE_URL}chapters/${chapter.id}/${chapter.notebook}` : null,
  );

  const done = $derived(app.progress[chapter.id]?.notebookDone ?? false);
</script>

<div class="h-full overflow-auto bg-slate-50 px-4 py-10">
  {#if !links && !localCopy}
    <p class="mx-auto max-w-xl text-center text-sm text-slate-500">
      No notebook is available for this chapter.
    </p>
  {:else}
    <div class="mx-auto max-w-xl">
      <div class="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <div class="flex items-center gap-3">
          <div class="flex h-11 w-11 items-center justify-center rounded-lg bg-orange-50 text-2xl">
            📓
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-800">Chapter {chapter.id} notebook</h2>
            <p class="text-sm text-slate-500">{chapter.title}</p>
          </div>
        </div>

        <p class="mt-4 text-sm text-slate-600">
          The original Jupyter notebook runs deep-learning code (PyTorch/TensorFlow) that
          can't execute in the browser. Open it in one of these environments to run it with
          full GPU/library support:
        </p>

        {#if links}
          <div class="mt-5 space-y-2">
            <a
              href={links.colab}
              target="_blank"
              rel="noopener noreferrer"
              class="flex items-center justify-between rounded-lg border border-amber-200 bg-amber-50 px-4 py-3 text-sm font-medium text-amber-800 transition-colors hover:bg-amber-100"
            >
              <span>▶ Open in Google Colab</span>
              <span class="text-xs text-amber-500">recommended ·  runs in the cloud ↗</span>
            </a>
            <a
              href={links.github}
              target="_blank"
              rel="noopener noreferrer"
              class="flex items-center justify-between rounded-lg border border-slate-200 px-4 py-3 text-sm font-medium text-slate-700 transition-colors hover:bg-slate-50"
            >
              <span>◆ View on GitHub</span>
              <span class="text-xs text-slate-400">read-only ↗</span>
            </a>
            <a
              href={links.nbviewer}
              target="_blank"
              rel="noopener noreferrer"
              class="flex items-center justify-between rounded-lg border border-slate-200 px-4 py-3 text-sm font-medium text-slate-700 transition-colors hover:bg-slate-50"
            >
              <span>👁 Open in nbviewer</span>
              <span class="text-xs text-slate-400">rendered preview ↗</span>
            </a>
          </div>
        {/if}

        {#if localCopy}
          <a
            href={localCopy}
            download={`chapter-${chapter.id}.ipynb`}
            class="mt-2 flex items-center justify-between rounded-lg border border-slate-200 px-4 py-3 text-sm font-medium text-slate-700 transition-colors hover:bg-slate-50"
          >
            <span>⬇ Download the .ipynb</span>
            <span class="text-xs text-slate-400">bundled copy</span>
          </a>
        {/if}

        <label class="mt-5 flex items-center gap-2 border-t border-slate-100 pt-4 text-sm text-slate-600">
          <input
            type="checkbox"
            checked={done}
            onchange={(e) => app.markDone(chapter.id, "notebookDone", e.currentTarget.checked)}
          />
          Mark this chapter's notebook as done
        </label>
      </div>

      <p class="mt-3 text-center text-xs text-slate-400">
        Want to run code in the browser? Use the <span class="font-medium">Challenges</span> tab —
        small exercises run instantly with Pyodide.
      </p>
    </div>
  {/if}
</div>
