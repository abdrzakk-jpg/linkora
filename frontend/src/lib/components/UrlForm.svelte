<script lang="ts">
    import { faCircleXmark, faSpinner } from "@fortawesome/free-solid-svg-icons";
    import Button from "./ui/button/button.svelte";
    import Input from "./ui/input/input.svelte";
    import Fa from "svelte-fa";

  let { loading, error, onsubmit } = $props();

  let inputUrl: string = $state('');
  let canSubmit: boolean = $derived(inputUrl.trim() !== '' && !loading);

  function handleSubmit() {
    if (canSubmit) onsubmit(inputUrl.trim());
  }

  function handleKeydown(e:KeyboardEvent) {
    if (e.key === 'Enter') handleSubmit();
  }
</script>

<div class="flex flex-col gap-3.5">
  <div class="flex flex-col gap-[0.3rem]">
    <label for="url-input" class="text-xs font-normal tracking-[-0.008em] leading-none
                                   text-[#aeaeb2] dark:text-[#636366] select-none">
      URL to shorten
    </label>
    <Input
      id="url-input"
      type="url"
      placeholder="https://example.com/very/long/path"
      bind:value={inputUrl}
      onkeydown={handleKeydown}
      disabled={loading}
      class=" disabled:opacity-[0.45] disabled:cursor-not-allowed {error ? 'border-error focus:!shadow-[0_0_0_2.5px_rgba(232,49,81,0.16)]' : 'border-[#d2d2d7] dark:border-[#38383a]'}"
    />
    
  </div>

  {#if error}
    <div role="alert"
         class="flex items-start gap-[0.45rem] px-3 py-2.5
                bg-error/10
                border border-error/25
                text-[13px] leading-[1.45]
                text-error">
      <Fa icon={faCircleXmark}/>
      <span>{error.message}</span>
    </div>
  {/if}

  <Button
    type="button"
    onclick={handleSubmit}
    disabled={!canSubmit}
    aria-busy={loading}>
    {#if loading}
      <span class="w-[13px] h-[13px] shrink-0 rounded-full border-[1.75px]
                   border-white/30 border-t-white animate-spin
                   motion-reduce:animate-none motion-reduce:opacity-60"
            aria-hidden="true">
            <Fa icon={faSpinner}/>
          </span>
      Shortening…
    {:else}
      Shorten URL
    {/if}
  </Button>
</div>