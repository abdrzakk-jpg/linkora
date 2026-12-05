<script>
  let { loading, error, onsubmit } = $props();

  let inputUrl = $state('');
  let canSubmit = $derived(inputUrl.trim() !== '' && !loading);

  function handleSubmit() {
    if (canSubmit) onsubmit(inputUrl.trim());
  }

  function handleKeydown(e) {
    if (e.key === 'Enter') handleSubmit();
  }
</script>

<div class="flex flex-col gap-3.5">
  <div class="flex flex-col gap-[0.3rem]">
    <label for="url-input" class="text-xs font-normal tracking-[-0.008em] leading-none
                                   text-[#aeaeb2] dark:text-[#636366] select-none">
      URL to shorten
    </label>
    <input
      id="url-input"
      type="url"
      placeholder="https://example.com/very/long/path"
      bind:value={inputUrl}
      onkeydown={handleKeydown}
      disabled={loading}
      autocomplete="off"
      spellcheck="false"
      class="w-full h-11 px-3.5
             bg-white dark:bg-[#2c2c2e]
             border text-[15px] tracking-[-0.02em]
             text-[#1d1d1f] dark:text-[#f5f5f7]
             caret-primary
             placeholder:text-[#aeaeb2] dark:placeholder:text-[#636366]
             outline-none transition-[border-color,box-shadow,background]
             focus:border-primary
             focus:shadow-[0_0_0_2.5px_rgba(43,175,192,0.14)]
             disabled:opacity-[0.45] disabled:cursor-not-allowed
             {error
               ? 'border-error focus:!shadow-[0_0_0_2.5px_rgba(232,49,81,0.16)]'
               : 'border-[#d2d2d7] dark:border-[#38383a]'}"
    />
  </div>

  {#if error}
    <div role="alert"
         class="flex items-start gap-[0.45rem] px-3 py-2.5
                bg-error/10
                border border-error/25
                text-[13px] leading-[1.45]
                text-error">
      <svg width="13" height="13" viewBox="0 0 16 16" fill="none" aria-hidden="true"
           class="shrink-0 mt-[1px]">
        <circle cx="8" cy="8" r="7" stroke="currentColor" stroke-width="1.5" />
        <line x1="8" y1="5" x2="8" y2="8.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" />
        <circle cx="8" cy="11" r="0.8" fill="currentColor" />
      </svg>
      <span>{error.message}</span>
    </div>
  {/if}

  <button
    type="button"
    onclick={handleSubmit}
    disabled={!canSubmit}
    aria-busy={loading}
    class="flex items-center justify-center gap-[0.45rem] w-full h-11 px-5
           bg-primary
           enabled:hover:bg-primary/90
           text-white text-[15px] tracking-[-0.02em]
           cursor-pointer transition-[background-color,opacity,transform] duration-100
           active:scale-[0.97]
           disabled:opacity-[0.38] disabled:cursor-not-allowed"
  >
    {#if loading}
      <span class="w-[13px] h-[13px] shrink-0 rounded-full border-[1.75px]
                   border-white/30 border-t-white animate-spin
                   motion-reduce:animate-none motion-reduce:opacity-60"
            aria-hidden="true"></span>
      Shortening…
    {:else}
      Shorten URL
    {/if}
  </button>
</div>