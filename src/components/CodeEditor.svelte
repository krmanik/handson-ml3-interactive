<script lang="ts">
  import { onMount, onDestroy } from "svelte";
  import { loadMonaco, type Monaco } from "../lib/monaco";

  interface Props {
    value: string;
    language?: string;
    /** Editor height in px; if omitted the editor auto-grows to fit content. */
    height?: number;
    minHeight?: number;
    readonly?: boolean;
    onChange?: (value: string) => void;
  }

  let {
    value = $bindable(),
    language = "python",
    height,
    minHeight = 60,
    readonly = false,
    onChange,
  }: Props = $props();

  let container: HTMLDivElement;
  let editor: ReturnType<Monaco["editor"]["create"]> | undefined;
  let applyingExternal = false;

  function fit() {
    if (height || !editor) return;
    const contentH = Math.max(minHeight, editor.getContentHeight());
    container.style.height = `${contentH}px`;
    editor.layout();
  }

  onMount(async () => {
    const monaco = await loadMonaco();
    if (!container) return; // unmounted before Monaco finished loading
    editor = monaco.editor.create(container, {
      value,
      language,
      theme: "course",
      readOnly: readonly,
      automaticLayout: true,
      minimap: { enabled: false },
      scrollBeyondLastLine: false,
      fontSize: 13,
      fontFamily: "var(--font-mono)",
      lineNumbers: "on",
      scrollbar: { alwaysConsumeMouseWheel: false },
      tabSize: 4,
    });

    editor.onDidChangeModelContent(() => {
      if (applyingExternal) return;
      value = editor!.getValue();
      onChange?.(value);
    });

    if (!height) {
      editor.onDidContentSizeChange(fit);
      fit();
    }
  });

  // Push external value changes (e.g. "reset to starter") into the model.
  $effect(() => {
    if (editor && value !== editor.getValue()) {
      applyingExternal = true;
      editor.setValue(value);
      applyingExternal = false;
    }
  });

  onDestroy(() => editor?.dispose());
</script>

<div
  bind:this={container}
  class="w-full overflow-hidden rounded-md border border-slate-700"
  style={height ? `height:${height}px` : ""}
></div>
