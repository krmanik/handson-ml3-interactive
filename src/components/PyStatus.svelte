<script lang="ts">
  import { onStatus, getPyodide, type LoadStatus } from "../lib/pyodide";

  let status = $state<LoadStatus>("idle");
  let detail = $state<string>("");

  $effect(() => onStatus((s, d) => {
    status = s;
    detail = d ?? "";
  }));

  const label = $derived(
    {
      idle: "Python: not loaded",
      loading: detail || "Loading Python…",
      ready: "Python ready",
      error: `Python failed: ${detail}`,
    }[status],
  );

  const dot = $derived(
    {
      idle: "bg-slate-400",
      loading: "bg-amber-400 animate-pulse",
      ready: "bg-emerald-500",
      error: "bg-red-500",
    }[status],
  );
</script>

<div class="flex items-center gap-2 text-xs text-slate-500">
  <span class="inline-block h-2 w-2 rounded-full {dot}"></span>
  <span>{label}</span>
  {#if status === "idle"}
    <button
      class="rounded border border-slate-300 px-2 py-0.5 hover:bg-slate-50"
      onclick={() => getPyodide()}
    >
      Load now
    </button>
  {/if}
</div>
