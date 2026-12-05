<!-- this card is a mutli-errors-card, so it useable to show 500 & 400 messages with status&optional message -->

<script>
    let {
        status,
        title = "Unexcepted Error",
        errMessage = "Unexcepted Error Occures !",
    } = $props();

    import { page } from "$app/state";
    import "../../app.css";

    let notFoundID = $state("");
    let pathname = $state(page.url.pathname);
    console.warn(pathname.includes("/re/"));

    if (pathname.includes("/re/")) {
        notFoundID = pathname.split("/")[2]; // catch redirect ID only
    }
</script>

<div class="flex items-center justify-center min-h-screen p-4">
    <div
        class="w-full max-w-119
           bg-white dark:bg-[#1c1c1e]
           border border-[#d2d2d7] dark:border-[#38383a]
           shadow-[0_1px_2px_rgba(0,0,0,0.04),0_4px_20px_rgba(0,0,0,0.07)]
           dark:shadow-[0_1px_3px_rgba(0,0,0,0.5),0_8px_32px_rgba(0,0,0,0.45)]">
        <div
            class="items-center justify-center max-h-96 px-8 pt-[1.625rem] pb-8 flex flex-col gap-3.5 max-[520px]:px-5 max-[520px]:pt-5 max-[520px]:pb-6 text-center">
            <h2 class="text-3xl">{title} {status}</h2>
            <hr />

            <!-- global error page -->
            <div class="text-slate-300">
                <p>{errMessage}</p>
                <!-- specific error for Requested Undeined ID (like /re/NOT_FOUND_ID,) -->
                {#if status == 404 && notFoundID.length > 0}
                    <p>
                        Undefined Redirect ID: <b class="text-slate-400">
                            {notFoundID}
                        </b>
                    </p>
                {/if}
            </div>
            <a href="/">
                <button
                    class="bg-primary py-1 px-6 rounded-lg hover:bg-primary/80 duration-200 cursor-pointer">
                    Home ?
                </button>
            </a>
        </div>
    </div>
</div>
