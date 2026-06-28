// PDF.js setup. The worker is bundled by Vite via the `?worker` suffix.
import * as pdfjs from "pdfjs-dist";
import PdfWorker from "pdfjs-dist/build/pdf.worker.mjs?worker";

pdfjs.GlobalWorkerOptions.workerPort = new PdfWorker();

export type { PDFDocumentProxy, PDFPageProxy } from "pdfjs-dist";
export const { TextLayer } = pdfjs;

export async function loadPdf(url: string) {
  return pdfjs.getDocument({ url }).promise;
}
