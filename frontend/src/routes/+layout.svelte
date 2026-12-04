<script>
  let { children } = $props();
</script>
<svelte:head>

  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="color-scheme" content="dark light" />
</svelte:head>

{@render children()}