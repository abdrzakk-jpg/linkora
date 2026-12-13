<script>
    import Fa from "svelte-fa";
    import Button from "./ui/button/button.svelte";
    import {
        faArrowRight,
        faCheck,
        faCopy,
    } from "@fortawesome/free-solid-svg-icons";
    import Input from "./ui/input/input.svelte";
    import Badge from "./ui/badge/badge.svelte";

    let { shortUrl, urlValid } = $props();

    let copied = $state(false);
    let copyTimer;

    async function copy() {
        if (!shortUrl) return;
        try {
            await navigator.clipboard.writeText(shortUrl);
            copied = true;
            clearTimeout(copyTimer);
            copyTimer = setTimeout(() => (copied = false), 2000);
        } catch {
            /* clipboard denied */
        }
    }

    function visit() {
        if (shortUrl) document.location.href = shortUrl.trim();
    }
</script>

<div
    class="flex flex-col gap-3 pt-2.5 border-t border-[#e8e8ed] dark:border-[#2c2c2e]"
    aria-live="polite"> 
    <!-- Validity row -->
    <div class="flex items-center justify-between gap-2">
        <span
            class="text-xs font-normal tracking-[-0.008em] text-[#aeaeb2] dark:text-[#636366]">
            Original URL
        </span>
        {#if urlValid === true}
            <Badge class="bg-success/80">Reachable</Badge>
            {:else if urlValid === false}
            <Badge class="bg-warning/80 text-slate-900">Unreachable</Badge>
            
        {/if}
    </div>

    <!-- Short URL + actions -->
    <div class="flex flex-col gap-[0.3rem]">
        <label
            for="short-out"
            class="text-xs font-normal tracking-[-0.008em] leading-none
                                   text-[#aeaeb2] dark:text-[#636366] select-none">
            Short link
        </label>
        <div class="flex gap-[0.375rem]">
            <Input id="short-out" type="text" value={shortUrl} readonly />

            <Button
                type="button"
                onclick={copy}
                aria-label={copied ? "Copied!" : "Copy link"}
                class="
               {copied
                    ? 'bg-success/10 border border-secondary/25 text-success'
                    : 'bg-white dark:bg-[#2c2c2e] border border-[#d2d2d7] dark:border-[#38383a] text-[#6e6e73] dark:text-[#aeaeb2] hover:bg-primary/10 hover:border-primary/40 hover:text-primary'}">
                {#if copied}
                    <Fa icon={faCheck} />
                    Copied
                {:else}
                    Copy
                    <Fa icon={faCopy} />
                {/if}
            </Button>

            <Button type="button" onclick={visit}>
                visit
                <Fa icon={faArrowRight} />
            </Button>
        </div>
    </div>

    {#if urlValid === false}
        <p
            class="text-[13px] leading-normal tracking-[-0.01em] px-3 py-2.5
              text-warning
              bg-warning/10
              border border-warning/25">
            Link created — but the original URL appears unreachable.
            Double-check the address before sharing.
        </p>
    {/if}
</div>
