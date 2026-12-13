<script>
  import ShortenerCard from "#lib/components/ShortenerCard.svelte";
  let access_token = $props()
</script>

<svelte:head>
  <title>Linkora</title>
  <meta name="description" content="Shorten any URL instantly." />
</svelte:head>

<div
  class="min-h-screen bg-[#f5f5f7] dark:bg-black text-[#1d1d1f] dark:text-[#f5f5f7] font-body transition-colors  **:rounded-lg" >
  <div
    class="min-h-screen flex items-center justify-center py-8 px-4
              max-[520px]:items-start max-[520px]:pt-14 max-[520px]:pb-4 max-[520px]:px-3"
  >
    <ShortenerCard access_token={access_token}/>
  </div>
</div>
