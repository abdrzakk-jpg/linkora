
<script lang="ts">
  import * as Sheet from "#lib/components/ui/sheet/index.ts";
  import { Button } from "#lib/components/ui/button/index.ts";
  import { Menu } from "lucide-svelte";

  let mobileMenuOpen = $state(false);
</script>

<header class="w-full border-b bg-background">
  <nav
    class="grid h-16 w-full grid-cols-2 items-center px-5 md:grid-cols-3 md:px-8"
  >
    <!-- Brand -->
    <a
      href="/"
      class="text-xl font-bold tracking-tight text-foreground"
    >
      Linkora<span class="text-primary">.</span>
    </a>

    <!-- Desktop navigation -->
    <div class="hidden items-center justify-center gap-8 md:flex">
      <a
        href="/shorturl"
        class="text-sm font-medium text-muted-foreground transition-colors hover:text-foreground"
      >
        Short URL
      </a>

      <a
        href="/pricing"
        class="text-sm font-medium text-muted-foreground transition-colors hover:text-foreground"
      >
        Pricing
      </a>
    </div>

    <!-- Desktop actions -->
    <div class="hidden items-center justify-end gap-3 md:flex">
      <Button variant="ghost" href="/signin">
        Sign in
      </Button>

      <Button href="/signup">
        Sign up
      </Button>
    </div>

    <!-- Mobile menu -->
    <div class="flex justify-end md:hidden">
      <Sheet.Root bind:open={mobileMenuOpen}>
        <Sheet.Trigger
          class="inline-flex size-10 items-center justify-center rounded-md hover:bg-muted"
          aria-label="Open navigation menu"
        >
          <Menu class="size-5" />
        </Sheet.Trigger>

        <Sheet.Content side="right" class="w-[280px]">
          <Sheet.Header>
            <Sheet.Title class="text-left">
              Linkora<span class="text-primary">.</span>
            </Sheet.Title>
          </Sheet.Header>

          <div class="mt-8 flex flex-col gap-2">
            <a
              href="/shorturl"
              onclick={() => (mobileMenuOpen = false)}
              class="rounded-md px-3 py-2.5 text-sm font-medium transition-colors hover:bg-muted"
            >
              Short URL
            </a>

            <a
              href="/pricing"
              onclick={() => (mobileMenuOpen = false)}
              class="rounded-md px-3 py-2.5 text-sm font-medium transition-colors hover:bg-muted"
            >
              Pricing
            </a>

            <div class="my-3 border-t"></div>

            <Button
              variant="outline"
              href="/signin"
              class="w-full"
              onclick={() => (mobileMenuOpen = false)}
            >
              Sign in
            </Button>

            <Button
              href="/signup"
              class="w-full"
              onclick={() => (mobileMenuOpen = false)}
            >
              Sign up
            </Button>
          </div>
        </Sheet.Content>
      </Sheet.Root>
    </div>
  </nav>
</header>
