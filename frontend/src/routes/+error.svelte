<!-- catch error's and Setup a Card with errMsg & stat -->


<script lang="ts">
    import { page } from "$app/state";
    import MultiErrorCard from "#lib/components/MultiErrorCard.svelte";
    import { errMessagesObj } from "../../static/errorMessages";
    import { onMount } from "svelte";

    let page_status: number = $state(page.status);
    let errMsg: string = errMessagesObj[String(page_status)]; // convert status_code to string to reach the target erro & err_message
    console.log(page_status)
    onMount(() => {
        document.title = page_status+" "+errMsg.split(":")[0];
    });
</script>

<div class="**:rounded-lg">
    <!-- load errMsg as {key:value} with Type=String, where ::: title=key (errMsg.split(":")[0]), errMsg=value (errMsg.split(":")[1]) -->
    <MultiErrorCard
        title={errMsg.split(":")[0]}
        errMessage={errMsg.split(":")[1]}
        status={page_status} />
</div>
