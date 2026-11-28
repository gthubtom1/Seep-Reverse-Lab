// Display-only adapter for Pi Web PluginsConfig. Never use its output as identity.
function __seepPluginLabelV1(pkg, packages) {
  function describe(item) {
    const source = String(item.source || "");
    const npm = source.startsWith("npm:");
    const path = source.replace(/\\/g, "/").replace(/\/+$/, "");
    let name = String(item.packageName || (npm ? source.slice(4) : ""));
    let author = "";
    if (name.startsWith("@") && name.includes("/")) {
      author = name.slice(0, name.indexOf("/"));
      name = name.slice(name.indexOf("/") + 1);
    }
    if (name) name = name.split("@")[0];
    if (!name) {
      name = path.split("/").pop() || source;
      name = name.replace(/(?:#|@)[^/]*$/, "").replace(/\.git$/, "");
      name = name.replace(/\.(?:[cm]?[jt]sx?)$/, "");
      if (name === "index") name = path.split("/").slice(-2, -1)[0] || name;
    }
    const gitOwner = path.match(/(?:github\.com[/:])([^/]+)\//);
    const parent = path.split("/").slice(-2, -1)[0];
    const qualifier = author || (gitOwner ? gitOwner[1] : npm ? "npm" : `local: ${parent || "plugin"}`);
    return { source, name: name || source, qualifier };
  }
  const current = describe(pkg);
  const collisions = (packages || []).map(describe).filter((other) =>
    other.name === current.name && other.source !== current.source);
  if (!collisions.length) return current.name;
  const qualifier = collisions.some((other) => other.qualifier === current.qualifier)
    ? current.source : current.qualifier;
  return `${current.name} (${qualifier})`;
}

// Node test export; excluded from the browser injection.
module.exports = { pluginDisplayName: __seepPluginLabelV1 };
