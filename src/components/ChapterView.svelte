<script lang="ts">
  import { app, TABS } from "../lib/state.svelte";
  import { pdfUrl } from "../lib/content";
  import PdfViewer from "./PdfViewer.svelte";
  import Notebook from "./Notebook.svelte";
  import Exercises from "./Exercises.svelte";
  import Challenges from "./Challenges.svelte";
  import Notes from "./Notes.svelte";

  // Non-null in practice: ChapterView only renders when a chapter is active.
  const chapter = $derived(app.activeChapter!);
  const pdf = $derived(pdfUrl(chapter));
</script>

<div class="flex h-full flex-col">
  <header class="flex items-center gap-4 border-b border-slate-200 bg-white px-5 py-3">
    <div>
      <p class="text-xs font-semibold text-slate-400">Chapter {chapter.id}</p>
      <h2 class="text-lg font-bold text-slate-800">{chapter.title}</h2>
    </div>
    <nav class="ml-auto flex gap-1">
      {#each TABS as tab}
        <button
          class="rounded-md px-3 py-1.5 text-sm font-medium transition-colors {app.activeTab ===
          tab.id
            ? 'bg-slate-800 text-white'
            : 'text-slate-600 hover:bg-slate-100'}"
          onclick={() => (app.activeTab = tab.id)}
        >
          {tab.label}
        </button>
      {/each}
    </nav>
  </header>

  <div class="min-h-0 flex-1">
    <!-- Keyed so child components fully remount when the chapter switches. -->
    {#key chapter.id}
      {#if app.activeTab === "reader"}
        {#if pdf}
          <PdfViewer url={pdf} chapterId={chapter.id} />
        {:else}
          <div class="p-8 text-sm text-slate-500">No PDF supplied for this chapter.</div>
        {/if}
      {:else if app.activeTab === "notebook"}
        <Notebook {chapter} />
      {:else if app.activeTab === "exercises"}
        <Exercises {chapter} />
      {:else if app.activeTab === "challenges"}
        <Challenges {chapter} />
      {:else if app.activeTab === "notes"}
        <Notes {chapter} />
      {/if}
    {/key}
  </div>
</div>
