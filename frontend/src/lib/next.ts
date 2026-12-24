/** Only pages of this site: "//host" and "/\\host" would send the student to another website after signing in. */
export const safeNext = (next: string | null, fallback = "/dashboard") => (next && /^\/(?![/\\])[^\\\s]*$/.test(next) ? next : fallback);

/** `path` with the page to continue to afterwards, when there is a valid one. */
export const withNext = (path: string, next: string | null) => {
  const to = safeNext(next, "");
  return to ? `${path}?next=${encodeURIComponent(to)}` : path;
};
