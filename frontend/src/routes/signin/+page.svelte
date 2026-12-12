<script lang="ts">
    import { goto } from "$app/navigation";
    import { enhance } from "$app/forms";
    import { signinApi } from "#lib/scripts/APIs.ts";
    import { Toaster, toast } from "svelte-sonner";
    import Input from "#lib/components/ui/input/input.svelte";
    import Button from "#lib/components/ui/button/button.svelte";
    import "../../app.css";
    import {
        faCircleCheck,
        faCircleXmark,
        faEye,
        faEyeSlash,
        faSpinner,
        faLink,
    } from "@fortawesome/free-solid-svg-icons";
    import Fa from "svelte-fa";

    let username = $state("");
    let password = $state("");
    let remember = $state(false);
    let showPassword = $state(false);

    let loading = $state(false);
    let error = $state<string | null>(null);

    async function handleSubmit(event: SubmitEvent) {
        event.preventDefault();
        if (loading) return;

        loading = true;
        error = null;

        try {
            const response = await signinApi(username, password);

            if (response?.ok) {
                toast.success("تم تسجيل الدخول بنجاح!");
                setTimeout(() => {
                    goto("/");
                }, 1000);
            } else {
                const errData = await response?.json().catch(() => ({}));
                error =
                    errData.data.content ||
                    errData.message ||
                    "فشل تسجيل الدخول. تحقق من بياناتك.";
                toast.error(error);
            }
        } catch (err) {
            const message =
                err instanceof Error
                    ? err.message
                    : "حدث خطأ غير متوقع. يرجى المحاولة مرة أخرى.";
            error = message;
            toast.error(message);
        } finally {
            loading = false;
        }
    }
</script>

<svelte:head>
    <title>Login - Linkora</title>
    <meta
        name="description"
        content="سجل دخولك إلى Linkora لتقليل روابطك وإدارتها بسهولة" />
</svelte:head>

<!-- Toaster should always be rendered -->
<Toaster theme="system" position="top-right" />
<div
    class="min-h-screen bg-[#f5f5f7] dark:bg-black text-[#1d1d1f] dark:text-[#f5f5f7] font-body transition-colors flex items-center justify-center py-8 px-4">
    <div class="w-full max-w-[420px]">
        <article
            class="w-full bg-white dark:bg-[#1c1c1e] border border-[#d2d2d7] dark:border-[#38383a] shadow-[0_1px_2px_rgba(0,0,0,0.04),0_4px_20px_rgba(0,0,0,0.07)] dark:shadow-[0_1px_3px_rgba(0,0,0,0.5),0_8px_32px_rgba(0,0,0,0.45)] rounded-[16px] overflow-hidden">
            <header
                class="px-8 pt-[1.875rem] pb-6 border-b border-[#e8e8ed] dark:border-[#2c2c2e] text-center">
                <div
                    class="flex items-center justify-center gap-[0.45rem] mb-[0.45rem]">
                    <Fa
                        icon={faLink}
                        class="w-5 h-5 shrink-0 text-primary"
                        aria-hidden="true" />

                    <span
                        class="font-display text-[1.3125rem] font-semibold tracking-[-0.022em] leading-none text-[#1d1d1f] dark:text-[#f5f5f7]">
                        Linkora
                    </span>
                </div>
                <h1
                    class="text-[1.5rem] font-semibold tracking-[-0.02em] text-[#1d1d1f] dark:text-[#f5f5f7] mb-1">
                    Login Page 
                </h1>
                <p
                    class="text-sm font-normal tracking-[-0.014em] leading-[1.43] text-[#6e6e73] dark:text-[#aeaeb2]">
                    Fill The Fields To Login
                </p>
            </header>

            <form
                onsubmit={handleSubmit}
                method="POST"
                action="/signin"
                class="px-8 pt-[1.625rem] pb-8 flex flex-col gap-3.5">
                {#if error}
                    <div
                        role="alert"
                        class="flex items-start gap-[0.45rem] px-3 py-2.5 text-[13px] leading-[1.45] text-error bg-error/10 border border-error/25 rounded-[8px]">
                        <Fa
                            icon={faCircleXmark}
                            class="text-error shrink-0 mt-0.5" />
                        <span>{error}</span>
                    </div>
                {/if}

                <!-- Username/Email Field -->
                <div class="flex flex-col gap-[0.3rem]">
                    <label
                        for="username"
                        class="text-xs font-normal tracking-[-0.008em] leading-none text-[#aeaeb2] dark:text-[#636366] select-none">
                        
                    </label>

                    <Input placeholder="username" id="username" type="text" bind:value={username} disabled={loading} />
                </div>

                <!-- Password Field with Show/Hide Toggle -->
                <div class="flex flex-col gap-[0.3rem]">
                    <div class="flex items-center justify-between">
                        <label
                            for="password"
                            class="text-xs font-normal tracking-[-0.008em] leading-none text-[#aeaeb2] dark:text-[#636366] select-none">
                            Password
                        </label>
                        <a
                            href="/forgot-password"
                            class="text-xs font-medium tracking-[-0.008em] text-primary hover:underline">
                            Forgot Password?
                        </a>
                    </div>
                    <div class="relative">
                        <Input
                            placeholder="Strong Password"
                            id="password"
                            type={showPassword ? "password" : "text"}
                            bind:value={password}
                            disabled={loading} />
                        <button
                            type="button"
                            onclick={() => (showPassword = !showPassword)}
                            class="absolute inset-y-0 right-3 flex items-center pr-3 text-[#6e6e73] dark:text-[#aeaeb2] hover:text-primary dark:hover:text-primary transition-colors"
                            aria-label={showPassword
                                ? "Hide Password"
                                : "Show Password"}>
                            <Fa
                                icon={showPassword ? faEyeSlash : faEye}
                                class="w-5 h-5" />
                        </button>
                    </div>
                </div>

                <!-- Remember Me -->
                <div class="flex items-center justify-between">
                    <label
                        class="inline-flex items-center gap-2 cursor-pointer">
                        <input
                            type="checkbox"
                            bind:checked={remember}
                            disabled={loading}
                            class="w-4 h-4 shrink-0 rounded-[4px] border-[#d2d2d7] dark:border-[#38383a] text-primary focus:ring-2 focus:ring-primary/20 focus:ring-offset-2 focus:ring-offset-white dark:focus:ring-offset-[#1c1c1e] transition-colors cursor-pointer" />
                        <span
                            class="text-sm font-normal tracking-[-0.014em] leading-[1.43] text-[#6e6e73] dark:text-[#aeaeb2] select-none">
                            Remember Me
                        </span>
                    </label>
                </div>

                <!-- Submit Button -->

                <Button type="submit" disabled={loading} aria-busy={loading}>
					{#if loading}
                    <Fa icon={faSpinner} class="w-[13px] h-[13px] shrink-0 animate-spin motion-reduce:animate-none motion-reduce:opacity-60" aria-hidden="true" />
                    Logging In
                {:else}
                    Login
                {/if}
				</Button>

                <!-- Sign Up Link -->
                <p
                    class="text-center text-sm font-normal tracking-[-0.014em] leading-[1.43] text-[#6e6e73] dark:text-[#aeaeb2]">
                    New Here?<a
                        href="/signup"
                        class="font-medium text-primary hover:underline">
                        Join Us !
                    </a>
                </p>
            </form>
        </article>
    </div>
</div>

<style>
    :global(.font-display) {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto,
            "Helvetica Neue", Arial, sans-serif;
    }
</style>
