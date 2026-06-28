/** Simple trailing-edge debounce. */
export function debounce<A extends unknown[]>(
  fn: (...args: A) => void,
  ms: number,
): (...args: A) => void {
  let t: ReturnType<typeof setTimeout> | undefined;
  return (...args: A) => {
    clearTimeout(t);
    t = setTimeout(() => fn(...args), ms);
  };
}

/** Normalize an .ipynb `source` field (string | string[]) to a single string. */
export function joinSource(source: string[] | string): string {
  return Array.isArray(source) ? source.join("") : source;
}

/** Normalize an output text field the same way. */
export function joinText(text: string[] | string | undefined): string {
  if (!text) return "";
  return Array.isArray(text) ? text.join("") : text;
}
