<a href="https://tetraxp.com/art"><img src="frames/sleeve.svg" width="100%" alt="TETRA. At war with entropy. A figure bursts into flame above blue water. Open the collage archive."></a>

I’m John, an artist and infrastructure engineer from the Bronx. I started with [visual art](https://tetraxp.com/art) and got into [music](https://tetraxp.com/music) later. I make both as **TETRA**.

I built [my archive](https://tetraxp.com/build) in Next.js and run it on Cloudflare Workers. When you skip to the last verse of a track, the player asks for just that part of the file using HTTP range requests. After each deploy, I run Playwright against the live site.

### Tools I built for XPRMTS

[**live-scan**](https://github.com/TetraXP/live-scan) streams homepage checks as they finish on [XPRMTS Studio](https://xprmts.studio). Each redirect gets a fresh destination check. The whole scan shares one eight-second deadline.

[**facts**](https://github.com/TetraXP/facts) checks the templates in [my print shop](https://xprmts.com) for conflicting shipping times and return policies. If a page promises the wrong delivery window, the CLI points to the file and line to fix.

[**XPRMTS UI**](https://github.com/XPRMTS/xprmts-ui) is my component library. The [uptime history](https://ui.xprmts.com/uptime-history) component keeps missing reports separate from days with zero downtime.

<details>
<summary>How missing days affect uptime</summary>

Here’s the output of the [incident importer](https://github.com/XPRMTS/xprmts-ui/blob/main/docs/data.md#import-service-incidents) for a four-day sample.

```json
{
  "start": "2024-02-28",
  "services": [
    {
      "name": "Playback",
      "minutes": [10, 25, null, 0]
    }
  ]
}
```

The service was down for 10 minutes on day one and 25 on day two. Day three has no report (`null`). Day four was online all day (`0`). Only three days count, so 35 minutes down over 4,320 monitored minutes gives **99.19% uptime**.

</details>

<details>
<summary>How I test XPRMTS UI</summary>

<img src="frames/ci.svg" width="520" alt="A pull request, push to main, or manual run starts two jobs. Both run npm ci. One checks source and builds the library. The other builds the library and gallery, then runs browser tests.">

The [GitHub Actions workflow](https://github.com/XPRMTS/xprmts-ui/blob/main/.github/workflows/ci.yml) runs two jobs in parallel. Both start with a clean install on Node.js 24. One checks the source and builds the library. The other builds the library and gallery, then runs the browser tests.

</details>
