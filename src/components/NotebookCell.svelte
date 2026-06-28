<script lang="ts">
  import CodeEditor from "./CodeEditor.svelte";
  import { runPython, type RunResult } from "../lib/pyodide";
  import { renderMarkdown } from "../lib/markdown";
  import { joinSource, joinText } from "../lib/util";
  import type { NotebookCell } from "../lib/types";

  interface Props {
    cell: NotebookCell;
    index: number;
    source: string;
    onEdit: (index: number, source: string) => void;
  }
  let { cell, index, source = $bindable(), onEdit }: Props = $props();

  let running = $state(false);
  let result = $state<RunResult | null>(null);
  let mdEditing = $state(false);

  // Static outputs that shipped inside the .ipynb (shown until the user re-runs).
  const savedOutputs = $derived(cell.outputs ?? []);

  async function run() {
    running = true;
    result = await runPython(source);
    running = false;
  }

  function handleChange(v: string) {
    source = v;
    onEdit(index, v);
  }

  function savedStreamText(): string {
    return savedOutputs
      .filter((o) => o.output_type === "stream")
      .map((o) => joinText(o.text))
      .join("");
  }

  function savedResultText(): string {
    return savedOutputs
      .filter((o) => o.output_type === "execute_result" || o.output_type === "display_data")
      .map((o) => joinText(o.data?.["text/plain"]))
      .join("\n");
  }

  function savedImages(): string[] {
    return savedOutputs
      .map((o) => o.data?.["image/png"])
      .filter((v): v is string | string[] => v != null)
      .map((v) => (Array.isArray(v) ? v.join("") : v));
  }

  function savedError(): string | null {
    const err = savedOutputs.find((o) => o.output_type === "error");
    return err ? `${err.ename}: ${err.evalue}` : null;
  }
</script>

{#if cell.cell_type === "markdown"}
  <div class="group relative rounded-md px-2 py-1">
    {#if mdEditing}
      <CodeEditor
        bind:value={source}
        language="markdown"
        onChange={handleChange}
      />
      <button
        class="mt-1 text-xs text-blue-600 hover:underline"
        onclick={() => (mdEditing = false)}
      >
        Done
      </button>
    {:else}
      <!-- eslint-disable-next-line svelte/no-at-html-tags -->
      <div class="prose-min" ondblclick={() => (mdEditing = true)} role="presentation">
        {@html renderMarkdown(source)}
      </div>
      <button
        class="absolute right-1 top-1 hidden rounded bg-slate-200 px-1.5 py-0.5 text-xs text-slate-600 group-hover:block"
        onclick={() => (mdEditing = true)}
      >
        edit
      </button>
    {/if}
  </div>
{:else if cell.cell_type === "code"}
  <div class="rounded-md border border-slate-200 bg-white">
    <div class="flex items-center gap-2 border-b border-slate-100 px-2 py-1">
      <button
        class="rounded bg-emerald-600 px-2 py-0.5 text-xs font-medium text-white hover:bg-emerald-700 disabled:opacity-50"
        onclick={run}
        disabled={running}
      >
        {running ? "Running…" : "▶ Run"}
      </button>
      <span class="text-xs text-slate-400">In [{cell.execution_count ?? " "}]</span>
    </div>
    <CodeEditor bind:value={source} language="python" onChange={handleChange} />

    {#if result}
      <!-- Live output from the user's run -->
      {@render outputBlock(result.stdout, result.result, result.stderr, result.images, result.error)}
    {:else if savedOutputs.length}
      <!-- Output that shipped with the notebook -->
      {@render outputBlock(
        savedStreamText(),
        savedResultText(),
        savedError() ?? "",
        savedImages(),
        savedError() != null,
      )}
    {/if}
  </div>
{:else}
  <pre class="rounded-md bg-slate-50 p-2 text-xs text-slate-500">{joinSource(cell.source)}</pre>
{/if}

{#snippet outputBlock(
  stdout: string,
  resultText: string | null,
  stderr: string,
  images: string[],
  isError: boolean,
)}
  <div class="space-y-1 border-t border-slate-100 px-3 py-2 text-sm">
    {#if stdout}
      <pre class="overflow-x-auto whitespace-pre-wrap font-mono text-xs text-slate-800">{stdout}</pre>
    {/if}
    {#if resultText}
      <pre class="overflow-x-auto whitespace-pre-wrap font-mono text-xs text-slate-900">{resultText}</pre>
    {/if}
    {#if stderr}
      <pre
        class="overflow-x-auto whitespace-pre-wrap font-mono text-xs {isError
          ? 'text-red-600'
          : 'text-amber-600'}">{stderr}</pre>
    {/if}
    {#each images as img}
      <img src={`data:image/png;base64,${img}`} alt="figure output" class="max-w-full" />
    {/each}
  </div>
{/snippet}
