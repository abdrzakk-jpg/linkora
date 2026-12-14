<script>
  // import Navbar from '#lib/components/Navbar.svelte';
  import "../app.css";
  import Navbar from '#lib/components/Navbar.svelte'
  import {Toaster} from "svelte-sonner";
  let { children } = $props();
</script>
<svelte:head>
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="color-scheme" content="dark light" />
</svelte:head>

<Navbar />
<!-- Toaster should always be rendered -->
<Toaster theme="system" position="top-right" richColors />
{@render children()}