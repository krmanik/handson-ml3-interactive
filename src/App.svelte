<script lang="ts">
  import { onMount } from "svelte";
  import { app } from "./lib/state.svelte";
  import Sidebar from "./components/Sidebar.svelte";
  import ChapterView from "./components/ChapterView.svelte";

  let error = $state<string | null>(null);

  onMount(() => {
    app.init().catch((e) => (error = e instanceof Error ? e.message : String(e)));
  });
</script>

<div class="flex h-full text-slate-900">
  {#if error}
    <div class="m-auto max-w-md rounded-lg bg-red-50 p-6 text-red-700">
      <h2 class="font-bold">Failed to start</h2>
      <p class="mt-1 text-sm">{error}</p>
    </div>
  {:else if !app.loaded}
    <div class="m-auto text-slate-400">Loading course…</div>
  {:else}
    <Sidebar />
    <main class="min-w-0 flex-1">
      {#if app.activeChapter}
        <ChapterView />
      {:else}
        <div class="flex h-full items-center justify-center text-slate-400">
          No chapters found.
        </div>
      {/if}
    </main>
  {/if}
</div>
