<script lang="ts">
  import { notesStore } from "../lib/db";
  import { renderMarkdown } from "../lib/markdown";
  import { debounce } from "../lib/util";
  import type { ChapterMeta } from "../lib/types";

  interface Props {
    chapter: ChapterMeta;
  }
  let { chapter }: Props = $props();

  let markdown = $state("");
  let savedAt = $state<number | null>(null);
  let loading = $state(true);

  const persist = debounce((id: string, md: string) => {
    const ts = Date.now();
    notesStore.set(id, { markdown: md, updatedAt: ts });
    savedAt = ts;
  }, 500);

  $effect(() => {
    const ch = chapter;
    loading = true;
    (async () => {
      const saved = await notesStore.get(ch.id);
      if (chapter.id !== ch.id) return;
      markdown = saved?.markdown ?? "";
      savedAt = saved?.updatedAt ?? null;
      loading = false;
    })();
  });

  function onInput(v: string) {
    markdown = v;
    persist(chapter.id, v);
  }
</script>

<div class="flex h-full flex-col">
  <div class="flex items-center border-b border-slate-200 bg-white px-4 py-2 text-sm text-slate-500">
    <span>Markdown notes — saved locally</span>
    {#if savedAt}
      <span class="ml-auto text-xs">saved {new Date(savedAt).toLocaleTimeString()}</span>
    {/if}
  </div>
  <div class="grid flex-1 grid-cols-2 divide-x divide-slate-200 overflow-hidden">
    <textarea
      class="resize-none bg-white p-4 font-mono text-sm outline-none"
      placeholder="# Chapter notes&#10;&#10;Write anything here…"
      value={markdown}
      oninput={(e) => onInput(e.currentTarget.value)}
      disabled={loading}
    ></textarea>
    <!-- eslint-disable-next-line svelte/no-at-html-tags -->
    <div class="prose-min overflow-auto bg-slate-50 p-4">
      {@html renderMarkdown(markdown || "*Preview appears here.*")}
    </div>
  </div>
</div>
