/**
 * Runnable Node.js ESM starter for datapipes/ats-company-jobs-scraper.
 */

const ACTOR_ID = 'datapipes/ats-company-jobs-scraper';

const runInput = {
    targets: [
        'ashby:linear',
        'greenhouse:stripe',
        'personio:personio',
        'lever-eu:siteimprove',
        'rippling:rippling',
    ],
    keywords: ['engineer', 'sales', 'security'],
    requiredTechTags: [],
    remoteOnly: false,
    postedWithinDays: 30,
    outputMode: 'jobs',
    maxJobsPerCompany: 15,
    maxTotalJobs: 50,
};

async function main() {
    if (process.argv.includes('--dry-run')) {
        console.log(
            JSON.stringify(
                {
                    actor: ACTOR_ID,
                    memoryMbytes: 256,
                    maxTotalChargeUsd: 0.5,
                    pricingUsdPer1k: 2.0,
                    input: runInput,
                },
                null,
                2,
            ),
        );
        return;
    }

    const token = process.env.APIFY_TOKEN;
    if (!token) {
        console.error('ERROR: Set APIFY_TOKEN in your environment first.');
        process.exitCode = 1;
        return;
    }

    const { ApifyClient } = await import('apify-client');
    const client = new ApifyClient({ token });
    const run = await client.actor(ACTOR_ID).call(runInput, {
        memory: 256,
        maxTotalChargeUsd: 0.5,
    });
    const { items } = await client.dataset(run.defaultDatasetId).listItems();
    const withTech = items.filter(
        (r) =>
            (Array.isArray(r.techStackTags) && r.techStackTags.length > 0) ||
            (Array.isArray(r.complianceTags) && r.complianceTags.length > 0),
    );
    console.log(`Extracted ${items.length} ATS roles; ${withTech.length} matched JD tech/compliance signals.`);
}

main().catch((err) => {
    console.error(err);
    process.exitCode = 1;
});
