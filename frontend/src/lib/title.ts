"use client";

import { usePathname } from "next/navigation";
import { useEffect } from "react";

let wanted: string | null = null;
let watching = false;
const apply = () => { if (wanted && document.title !== wanted) document.title = wanted; };

/** The browser tab and history show which page this is, in the student's language. Next.js writes the site title
 * into <head> after the page has loaded, so the page's own title is put back when that happens. */
export function usePageTitle(title: string | null | undefined) {
  const path = usePathname();
  useEffect(() => {
    if (!title) return;
    const mine = `${title} · IELTS Path`;
    wanted = mine;
    apply();
    if (!watching) {
      watching = true;
      new MutationObserver(apply).observe(document.head, { childList: true, subtree: true, characterData: true });
    }
    return () => { if (wanted === mine) wanted = null; };
  }, [title, path]);
}
