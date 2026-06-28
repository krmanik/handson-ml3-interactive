<script lang="ts">
  import { loadPdf, TextLayer, type PDFDocumentProxy } from "../lib/pdf";
  import { readingStore } from "../lib/db";
  import { debounce } from "../lib/util";

  interface Props {
    url: string;
    chapterId: string;
  }
  let { url, chapterId }: Props = $props();

  let scroller = $state<HTMLDivElement>();
  let doc = $state<PDFDocumentProxy | null>(null);
  let numPages = $state(0);
  let current = $state(1);
  let scale = $state(1.3);
  let error = $state<string | null>(null);
  let estHeight = $state(800); // placeholder height until a page renders
  let restored = $state(false); // becomes true once the saved page is applied

  const persistPage = debounce((id: string, page: number, s: number) => {
    readingStore.set(id, { page, scale: s, updatedAt: Date.now() });
  }, 400);

  const btnCls =
    "rounded border border-slate-300 bg-white px-2 py-1 text-slate-700 hover:bg-slate-50 disabled:opacity-40";

  // Per-page DOM nodes + bookkeeping, indexed 0-based.
  const pageEls: HTMLDivElement[] = [];
  const renderedAt: number[] = []; // scale a page was last rendered at (0 = never)
  let observer: IntersectionObserver | undefined;
  let renderEpoch = 0; // bumped on zoom to invalidate cached renders

  async function renderPage(i: number) {
    const d = doc;
    if (!d) return;
    const el = pageEls[i];
    if (!el || renderedAt[i] === scale) return;
    const epoch = renderEpoch;
    const page = await d.getPage(i + 1);
    if (epoch !== renderEpoch || !pageEls[i]) return;
    const viewport = page.getViewport({ scale });

    const canvas = document.createElement("canvas");
    const ratio = window.devicePixelRatio || 1;
    canvas.width = viewport.width * ratio;
    canvas.height = viewport.height * ratio;
    canvas.style.width = `${viewport.width}px`;
    canvas.style.height = `${viewport.height}px`;
    canvas.className = "block bg-white shadow-md";
    const ctx = canvas.getContext("2d")!;
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);

    // Wrapper sized to the page; holds the canvas plus a selectable text layer.
    const wrap = document.createElement("div");
    wrap.className = "relative";
    wrap.style.width = `${viewport.width}px`;
    wrap.style.height = `${viewport.height}px`;
    wrap.style.setProperty("--scale-factor", String(scale));
    wrap.appendChild(canvas);

    await page.render({ canvasContext: ctx, viewport }).promise;
    if (epoch !== renderEpoch) return;

    // Build the transparent, selectable text layer over the rendered canvas.
    const textDiv = document.createElement("div");
    textDiv.className = "textLayer";
    const textLayer = new TextLayer({
      textContentSource: page.streamTextContent(),
      container: textDiv,
      viewport,
    });
    await textLayer.render();
    if (epoch !== renderEpoch) return;
    wrap.appendChild(textDiv);

    el.style.height = `${viewport.height}px`;
    el.replaceChildren(wrap);
    renderedAt[i] = scale;
  }

  function getObserver(): IntersectionObserver {
    // Lazily built once the scroller exists; renders pages just before they
    // enter the viewport and tracks the most-visible page number.
    if (!observer) {
      observer = new IntersectionObserver(
        (entries) => {
          for (const e of entries) {
            const idx = Number((e.target as HTMLElement).dataset.page);
            if (e.isIntersecting) {
              renderPage(idx);
              if (e.intersectionRatio > 0.5) current = idx + 1;
            }
          }
        },
        { root: scroller ?? null, rootMargin: "200px 0px", threshold: [0, 0.5, 1] },
      );
    }
    return observer;
  }

  function registerPage(node: HTMLDivElement, i: number) {
    pageEls[i] = node;
    getObserver().observe(node);
    return {
      destroy() {
        observer?.unobserve(node);
        delete pageEls[i];
      },
    };
  }

  function scrollToPage(n: number) {
    const clamped = Math.min(numPages, Math.max(1, n));
    pageEls[clamped - 1]?.scrollIntoView({ block: "start", behavior: "smooth" });
  }

  function zoom(delta: number) {
    scale = Math.min(3, Math.max(0.5, +(scale + delta).toFixed(2)));
    renderEpoch++; // invalidate cached renders
    renderedAt.fill(0);
    if (!scroller) return;
    const host = scroller.getBoundingClientRect();
    // Re-render whatever is currently on screen at the new scale.
    pageEls.forEach((el, i) => {
      if (!el) return;
      const r = el.getBoundingClientRect();
      if (r.bottom > host.top - 400 && r.top < host.bottom + 400) renderPage(i);
    });
  }

  // (Re)load whenever the URL changes.
  $effect(() => {
    const u = url;
    const id = chapterId;
    error = null;
    doc = null;
    numPages = 0;
    current = 1;
    restored = false;
    pageEls.length = 0;
    renderedAt.length = 0;
    observer?.disconnect();
    observer = undefined;
    (async () => {
      try {
        const [d, saved] = await Promise.all([loadPdf(u), readingStore.get(id)]);
        if (chapterId !== id) return; // chapter switched mid-load
        doc = d;
        numPages = d.numPages;
        renderedAt.length = numPages;
        renderedAt.fill(0);
        if (saved?.scale) scale = saved.scale;
        // Seed the placeholder height from page 1 so the scrollbar is sane.
        const first = await d.getPage(1);
        estHeight = first.getViewport({ scale }).height;
        // Jump to the last-read page once the placeholder divs have mounted.
        const target = saved?.page ?? 1;
        current = target;
        setTimeout(() => {
          if (chapterId !== id) return;
          if (target > 1) pageEls[target - 1]?.scrollIntoView({ block: "start" });
          restored = true;
        }, 60);
      } catch (e) {
        error = e instanceof Error ? e.message : String(e);
      }
    })();
  });

  // Persist the current page (and zoom) once the saved position is restored.
  $effect(() => {
    const p = current;
    const s = scale;
    if (restored && numPages) persistPage(chapterId, p, s);
  });
</script>

<div class="flex h-full flex-col">
  {#if error}
    <div class="m-4 rounded-md bg-red-50 p-4 text-sm text-red-700">
      Could not load PDF: {error}
    </div>
  {:else}
    <div class="flex items-center gap-2 border-b border-slate-200 bg-white px-3 py-2 text-sm">
      <button class={btnCls} onclick={() => scrollToPage(current - 1)} disabled={current <= 1}>
        ‹ Prev
      </button>
      <span class="flex items-center gap-1">
        Page
        <input
          class="w-14 rounded border border-slate-300 px-1 py-0.5 text-center tabular-nums"
          type="number"
          min="1"
          max={numPages || 1}
          value={current}
          onchange={(e) => scrollToPage(Number(e.currentTarget.value))}
        />
        / {numPages || "…"}
      </span>
      <button class={btnCls} onclick={() => scrollToPage(current + 1)} disabled={current >= numPages}>
        Next ›
      </button>
      <div class="ml-auto flex items-center gap-1">
        <button class={btnCls} onclick={() => zoom(-0.2)}>−</button>
        <span class="w-12 text-center tabular-nums">{Math.round(scale * 100)}%</span>
        <button class={btnCls} onclick={() => zoom(0.2)}>+</button>
      </div>
    </div>

    <div bind:this={scroller} class="flex-1 overflow-auto bg-slate-100 p-4">
      {#if numPages}
        <div class="mx-auto flex flex-col items-center gap-4" style="max-width:100%">
          {#each Array(numPages) as _, i (i)}
            <div
              data-page={i}
              use:registerPage={i}
              class="flex w-full items-center justify-center"
              style="min-height:{renderedAt[i] ? 'auto' : estHeight + 'px'}"
            >
              <span class="text-xs text-slate-400">page {i + 1}</span>
            </div>
          {/each}
        </div>
      {:else}
        <p class="text-sm text-slate-500">Loading PDF…</p>
      {/if}
    </div>
  {/if}
</div>
