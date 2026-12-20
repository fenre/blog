function fullSiteUrl(siteRoot, pathname) {
  if (!siteRoot) return pathname || "";
  const root = siteRoot.replace(/\/$/, "");
  if (!pathname || pathname === "/") return `${root}/`;
  const p = pathname.startsWith("/") ? pathname : `/${pathname}`;
  return root + p;
}

export default {
  locale: "no",
  alternateUrl: "/en/",
  eleventyComputed: {
    hreflangNo: (data) => {
      const base = (data.metadata?.siteUrl || "").replace(/\/$/, "");
      return fullSiteUrl(base, "/");
    },
    hreflangEn: (data) => {
      const base = (data.metadata?.siteUrl || "").replace(/\/$/, "");
      return fullSiteUrl(base, "/en/");
    },
    websiteJsonLd: (data) => {
      const base = (data.metadata?.siteUrl || "").replace(/\/$/, "");
      return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        name: data.metadata?.title,
        url: base,
        description: data.metadata?.description,
        inLanguage: "nb",
        publisher: {
          "@type": "Person",
          name: data.metadata?.author,
          url: base,
          sameAs: (data.metadata?.social || []).map((s) => s.url),
        },
      };
    },
  },
};
