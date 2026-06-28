// Markdown -> HTML with LaTeX math support (KaTeX). All content is local
// (bundled notebooks / the user's own notes), so we render trusted HTML.
import { Marked } from "marked";
import markedKatex from "marked-katex-extension";

const marked = new Marked({ gfm: true, breaks: false });
// Renders $inline$ and $$display$$ math. throwOnError:false leaves bad TeX as-is
// rather than blowing up the whole render.
marked.use(markedKatex({ throwOnError: false, nonStandard: true }));

export function renderMarkdown(src: string): string {
  return marked.parse(src) as string;
}
