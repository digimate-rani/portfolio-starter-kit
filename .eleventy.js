const Image = require("@11ty/eleventy-img");
const path = require("path");

async function imageShortcode(src, alt, sizes = "100vw", cls = "") {
  const fullSrc = path.isAbsolute(src) ? src : path.join("src", src.replace(/^\//, ""));

  const metadata = await Image(fullSrc, {
    widths: [400, 800, 1200],
    formats: ["webp", "jpeg"],
    outputDir: "./_site/images/",
    urlPath: "/images/",
    filenameFormat: function (id, src, width, format) {
      const name = path.basename(src, path.extname(src));
      return `${name}-${width}w.${format}`;
    },
    cacheOptions: {
      duration: "1d",
    },
  });

  const imageAttributes = {
    alt,
    sizes,
    loading: "lazy",
    decoding: "async",
  };

  if (cls) imageAttributes.class = cls;

  return Image.generateHTML(metadata, imageAttributes);
}

module.exports = function (eleventyConfig) {
  // Image shortcode - use in templates: {% image "images/headshots/photo.jpg", "Alt text" %}
  eleventyConfig.addAsyncShortcode("image", imageShortcode);

  eleventyConfig.addPassthroughCopy("src/css");

  // Keep src/images passthrough so unprocessed files (SVGs, favicons) still copy over
  eleventyConfig.addPassthroughCopy({ "src/images": "images" });

  // Favicon - copy to site root so it's served at /favicon.ico
  eleventyConfig.addPassthroughCopy({ "src/images/favicon": "/" });

  eleventyConfig.addCollection("workshops", function (collectionApi) {
    return collectionApi.getFilteredByGlob("src/workshops/*.md")
      .sort((a, b) => (a.data.order || 99) - (b.data.order || 99));
  });

  eleventyConfig.addCollection("blog", function (collectionApi) {
    return collectionApi.getFilteredByGlob("src/blog/*.md")
      .filter(p => !p.fileSlug.startsWith("_"))
      .sort((a, b) => b.date - a.date);
  });

  eleventyConfig.addCollection("blogCategories", function (collectionApi) {
    const posts = collectionApi.getFilteredByGlob("src/blog/*.md")
      .filter(p => !p.fileSlug.startsWith("_"));
    const cats = new Set();
    posts.forEach(p => { if (p.data.category) cats.add(p.data.category); });
    return [...cats].sort();
  });

  eleventyConfig.addFilter("postDate", function (dateObj) {
    const d = new Date(dateObj);
    return d.toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" });
  });

  eleventyConfig.addFilter("getPostIndex", function (posts, url) {
    return posts.findIndex(p => p.url === url);
  });

  return {
    dir: {
      input: "src",
      output: "_site",
      includes: "_includes"
    },
    templateFormats: ["njk", "md", "html"],
    markdownTemplateEngine: "njk",
    htmlTemplateEngine: "njk"
  };
};
