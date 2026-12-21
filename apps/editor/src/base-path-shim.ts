// Make the app work when served from a subpath (e.g. GitHub Pages
// /attrimicro-schematic-studio/). The app assumes it is hosted at `/`, so
// we strip the base prefix from reads and re-add it on writes.
const detected = location.pathname.startsWith("/attrimicro-schematic-studio")
  ? "/attrimicro-schematic-studio"
  : "";
const BASE = detected;

if (BASE) {
  const strip = (p: string) => (p.startsWith(BASE) ? p.slice(BASE.length) || "/" : p);
  const add = (p: string) => {
    if (typeof p !== "string") return p;
    if (p.startsWith(BASE) || !p.startsWith("/")) return p;
    return BASE + p;
  };

  // Location.prototype
  const proto = Object.getPrototypeOf(location);
  // pathname
  const origPathnameDesc = Object.getOwnPropertyDescriptor(proto, "pathname");
  if (origPathnameDesc && origPathnameDesc.get) {
    const origGet = origPathnameDesc.get.bind(location);
    Object.defineProperty(proto, "pathname", {
      get() {
        return strip(origGet());
      },
      set(v: string) {
        // assign via href to keep origin
        location.href = add(v);
      },
      configurable: true,
    });
  }
  // href getter/setter
  const origHrefDesc = Object.getOwnPropertyDescriptor(proto, "href");
  if (origHrefDesc && origHrefDesc.get && origHrefDesc.set) {
    const origGetHref = origHrefDesc.get.bind(location);
    const origSetHref = origHrefDesc.set.bind(location);
    Object.defineProperty(proto, "href", {
      get() {
        const u = new URL(origGetHref());
        u.pathname = strip(u.pathname);
        return u.toString();
      },
      set(v: string) {
        origSetHref(add(String(v)));
      },
      configurable: true,
    });
  }
  // assign / replace
  const origAssign = location.assign.bind(location);
  const origReplace = location.replace.bind(location);
  location.assign = (url: string | URL) => origAssign(add(String(url)));
  location.replace = (url: string | URL) => origReplace(add(String(url)));

  // history.pushState / replaceState
  const origPush = history.pushState.bind(history);
  const origReplaceState = history.replaceState.bind(history);
  history.pushState = (state: any, title: string, url?: string | URL | null) => {
    if (url != null) url = add(String(url));
    return origPush(state, title, url);
  };
  history.replaceState = (state: any, title: string, url?: string | URL | null) => {
    if (url != null) url = add(String(url));
    return origReplaceState(state, title, url);
  };

  // Global click handler to rewrite <a href="/..."> navigation.
  document.addEventListener(
    "click",
    (e) => {
      const target = (e.target as HTMLElement | null)?.closest?.("a");
      if (!target) return;
      const href = target.getAttribute("href");
      if (
        href &&
        href.startsWith("/") &&
        !href.startsWith(BASE) &&
        !href.startsWith("/api/") &&
        !href.startsWith("/assets/")
      ) {
        e.preventDefault();
        location.assign(href);
      }
    },
    true,
  );
}

export const APP_BASE = BASE;