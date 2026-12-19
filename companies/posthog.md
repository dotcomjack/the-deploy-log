# PostHog in The Deploy Log

21 rows in The Deploy Log are filed under PostHog. Every one carries a publisher's date, from September 25, 2026 to December 18, 2026.

The same rows are on [the PostHog page of the record](https://deployedbyai.com/log/company/97fc8c3bb9de/posthog/?k=repo).

## December 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-12-18 | [PostHog MCP client capabilities](https://deployedbyai.com/log/ba4a3740dea3/posthog-mcp-client-capabilities/?k=repo) | MCP analytics events now record the capabilities a client declares for each request, in both the JavaScript and Python SDKs. | [PostHog, PostHog MCP client capabilities](https://posthog.com/changelog?id=3209) |
| 2026-12-18 | [PostHog OpenTelemetry AI media](https://deployedbyai.com/log/b4b8487a1c2b/posthog-opentelemetry-ai-media/?k=repo) | PostHog's OpenTelemetry capture now includes media when full AI capture is enabled, and oversized spans are trimmed instead of failing the whole export request. | [PostHog, PostHog OpenTelemetry AI media](https://posthog.com/changelog?id=3210) |
| 2026-12-10 | [PostHog Apple Foundation Models](https://deployedbyai.com/log/69b1a4cddb5e/posthog-apple-foundation-models/?k=repo) | The iOS SDK captures turns from Apple Foundation Models in AI observability, including token usage, latency, errors, and tool calls, via postHog: on LanguageModelSession creation. | [PostHog, PostHog Apple Foundation Models](https://posthog.com/changelog?id=3202) |
| 2026-12-10 | [PostHog MCP input analytics](https://deployedbyai.com/log/8004d05a810a/posthog-mcp-input-analytics/?k=repo) | MCP analytics records the questions a tool asks and whether a user accepts, declines, or cancels, keeping typed responses and pre-filled values out of the event. | [PostHog, PostHog MCP input analytics](https://posthog.com/changelog?id=3198) |

## November 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-11-27 | [PostHog mobile SDKs 4.0](https://deployedbyai.com/log/8aebc176d7e7/posthog-mobile-sdks-4-0/?k=repo) | PostHog Android and iOS SDK 4.0, Flutter 6.0 and Kotlin Multiplatform 0.12/1.0 ship with Capture v1, per-event options and AI capture. | [PostHog, PostHog mobile SDKs 4.0](https://posthog.com/changelog?id=3178) |
| 2026-11-19 | [Manage CDC from MCP](https://deployedbyai.com/log/719bc1dd553a/manage-cdc-from-mcp/?k=repo) | MCP agents can check, enable, disable, resume, and configure CDC for Data Warehouse Postgres sources. | [PostHog, Manage CDC from MCP](https://posthog.com/changelog?id=3164) |
| 2026-11-19 | [PostHog Server SDKs capture v1](https://deployedbyai.com/log/ffea35d6a64c/posthog-server-sdks-capture-v1/?k=repo) | Node 6, Python 8, Go v2, and Rust 1.0 move capture to the v1 pipeline with separate analytics and AI capture lanes. | [PostHog, PostHog Server SDKs capture v1](https://posthog.com/changelog?id=3168) |
| 2026-11-09 | [PostHog Firebase Genkit tracing](https://deployedbyai.com/log/0807e2b40fab/posthog-firebase-genkit-tracing/?k=repo) | Firebase Genkit flows can send model, tool, and embedding traces to PostHog AI observability. | [PostHog, PostHog Firebase Genkit tracing](https://posthog.com/changelog?id=3139) |

## October 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-10-23 | [PostHog AI observability for Gemini](https://deployedbyai.com/log/5cdcfe517bb0/posthog-ai-observability-for-gemini/?k=repo) | AI observability captures foreground Gemini Interactions calls, including streamed responses, tool activity, usage, and supported media output. | [PostHog, PostHog AI observability for Gemini](https://posthog.com/changelog?id=3091) |
| 2026-10-22 | [Feature Flags setup in Wizard](https://deployedbyai.com/log/f8302852234b/feature-flags-setup-in-wizard/?k=repo) | Set up Feature Flags from the Wizard, creating inactive example flags and framework-appropriate evaluations. | [PostHog, Feature Flags setup in Wizard](https://posthog.com/changelog?id=3085) |
| 2026-10-22 | [React Native render crash capture](https://deployedbyai.com/log/1e9e32d03cc4/react-native-render-crash-capture/?k=repo) | Error Tracking captures fatal React render crashes in React Native 0.78 and later, including crashes that bypass the JavaScript error hook. | [PostHog, React Native render crash capture](https://posthog.com/changelog?id=3084) |
| 2026-10-22 | [Simpler MCP installations](https://deployedbyai.com/log/bd52c12f106e/simpler-mcp-installations/?k=repo) | Wizard detects local coding agents such as Claude Code and Codex, then installs the PostHog MCP connection by default. | [PostHog, Simpler MCP installations](https://posthog.com/changelog?id=3086) |
| 2026-10-02 | [Flutter replay masking](https://deployedbyai.com/log/f2c36734ae00/flutter-replay-masking/?k=repo) | Session Replay for Flutter can mask selected text ranges like account numbers or email addresses while leaving safe labels visible. | [PostHog, Flutter replay masking](https://posthog.com/changelog?id=3058) |
| 2026-10-02 | [OpenFeature provider for Elixir](https://deployedbyai.com/log/db30901d9a5c/openfeature-provider-for-elixir/?k=repo) | Elixir applications can evaluate Feature Flags through a new optional OpenFeature provider. | [PostHog, OpenFeature provider for Elixir](https://posthog.com/changelog?id=3060) |
| 2026-10-02 | [React Native fatal error recovery](https://deployedbyai.com/log/26d317065b30/react-native-fatal-error-recovery/?k=repo) | Error Tracking in React Native preserves fatal JavaScript exceptions through process crashes for reporting after relaunch. | [PostHog, React Native fatal error recovery](https://posthog.com/changelog?id=3057) |
| 2026-10-02 | [Ruby MCP analytics](https://deployedbyai.com/log/aa0fe02d5759/ruby-mcp-analytics/?k=repo) | Experimental MCP analytics is available for Ruby servers built with the Ruby MCP gem. | [PostHog, Ruby MCP analytics](https://posthog.com/changelog?id=3062) |
| 2026-10-02 | [SwiftUI tap autocapture](https://deployedbyai.com/log/cc9317a96bbd/swiftui-tap-autocapture/?k=repo) | The iOS SDK can now autocapture SwiftUI control taps with an opt-in configuration. | [PostHog, SwiftUI tap autocapture](https://posthog.com/changelog?id=3059) |
| 2026-10-01 | [PostHog HogQL batch export modifiers](https://deployedbyai.com/log/e87a5ced33cb/posthog-hogql-batch-export-modifiers/?k=repo) | HogQL-model batch exports can now use their own HogQL modifiers when created or updated. | [PostHog, PostHog HogQL batch export modifiers](https://posthog.com/changelog?id=3049) |

## September 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-09-28 | [PostHog Backfill App Store analytics](https://deployedbyai.com/log/dfa434b8e7fc/posthog-backfill-app-store-analytics/?k=repo) | Data Warehouse can backfill App Store Connect analytics from account inception or January 2024 on first sync, resync, or full refresh. | [PostHog, PostHog Backfill App Store analytics](https://posthog.com/changelog?id=3039) |
| 2026-09-26 | [PostHog AI Observability Backfill](https://deployedbyai.com/log/9dab67ea6557/posthog-ai-observability-backfill/?k=repo) | AI Observability evaluation can now run on data already collected, instead of only on new data as they arrive. | [PostHog, PostHog AI Observability Backfill](https://posthog.com/changelog?id=3037) |
| 2026-09-25 | [Flutter Replay Screenshots](https://deployedbyai.com/log/7d101715a344/flutter-replay-screenshots/?k=repo) | Session Replay for Flutter Android can use configurable screenshot resolution, JPEG quality, and native-screen pixel formats. | [PostHog, Flutter Replay Screenshots](https://posthog.com/changelog?id=3032) |
