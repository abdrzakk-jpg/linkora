
<script lang="ts">
  import * as NavigationMenu from "#lib/components/ui/navigation-menu";
  import * as Sheet from "#lib/components/ui/sheet";
  import { Button } from "#lib/components/ui/button";
  import { Menu } from "lucide-svelte";

  let mobileMenuOpen = $state(false);
</script>

<header class="w-full border-b bg-background">
  <nav class="mx-auto grid h-16 grid-cols-2 items-center px-5 md:grid-cols-3 md:px-8">
    <!-- Brand -->
    <a href="/" class="text-xl font-bold tracking-tight">
      Linkora<span class="text-primary">.</span>
    </a>
    
    <!-- Desktop Navigation -->
    <NavigationMenu.Root class="hidden md:flex">
      <NavigationMenu.List class="gap-2">

        <NavigationMenu.Item>
          <NavigationMenu.Link href="/shorturl">
            Short URL
          </NavigationMenu.Link>
        </NavigationMenu.Item>

        <NavigationMenu.Item>
          <NavigationMenu.Link href="/pricing">
            Pricing
          </NavigationMenu.Link>
        </NavigationMenu.Item>

      </NavigationMenu.List>
    </NavigationMenu.Root>

    <!-- Desktop Actions -->
    <div class="hidden justify-end gap-3 md:flex">
      <Button variant="outline" href="/signin">Sign in</Button>
      <Button href="/signup">Sign up</Button>
    </div>

    <!-- Mobile Navigation -->
    <div class="flex justify-end md:hidden">
      <Sheet.Root bind:open={mobileMenuOpen}>
        <Sheet.Trigger aria-label="Open menu" class="size-10">
          <Menu class="size-5" />
        </Sheet.Trigger>

        <Sheet.Content side="right" class="w-[280px]">
          <Sheet.Header>
            <Sheet.Title>
              Linkora<span class="text-primary">.</span>
            </Sheet.Title>
          </Sheet.Header>

          <div class="mt-8 flex flex-col gap-2">
            <Button
              variant="ghost"
              href="/shorturl"
              class="justify-start"
              onclick={() => mobileMenuOpen = false}
            >
              Short URL
            </Button>

            <Button
              variant="ghost"
              href="/pricing"
              class="justify-start"
              onclick={() => mobileMenuOpen = false}
            >
              Pricing
            </Button>

            <div class="my-3 border-t"></div>

            <Button
              variant="outline"
              href="/signin"
              onclick={() => mobileMenuOpen = false}
            >
              Sign in
            </Button>

            <Button
              href="/signup"
              onclick={() => mobileMenuOpen = false}
            >
              Sign up
            </Button>
          </div>
        </Sheet.Content>
      </Sheet.Root>
    </div>

  </nav>
</header>
