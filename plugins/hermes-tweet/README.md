# Hermes Tweet

Hermes Agent X/Twitter setup, read workflows, and guarded action operation.

## What It Does

- Installs Hermes Tweet through the Hermes runtime.
- Configures `XQUIK_API_KEY` without exposing the value.
- Uses `tweet_explore` before networked reads.
- Keeps `tweet_action` blocked until `HERMES_TWEET_ENABLE_ACTIONS=true`.
- Checks public examples for placeholder-only credentials.

## Install

```bash
claude plugin install hermes-tweet@alas
```

Install Hermes Tweet in Hermes Agent:

```bash
hermes plugins install Xquik-dev/hermes-tweet --enable
```

Configure the runtime with user-managed values:

```bash
export XQUIK_API_KEY="xq_your_api_key_here"
export HERMES_TWEET_ENABLE_ACTIONS=false
```

## Usage

```text
> install Hermes Tweet
> add Twitter tools to Hermes Agent
> use tweet_read from Hermes
> enable X actions in Hermes
```

## Safety

- Start with `tweet_explore` for local workflow discovery.
- Use `tweet_read` only after `XQUIK_API_KEY` is configured.
- Keep `tweet_action` blocked until `HERMES_TWEET_ENABLE_ACTIONS=true`.
- Keep real credentials out of prompts, files, issues, and logs.

Xquik is an independent third-party service. Not affiliated with X Corp. "Twitter" and "X" are trademarks of X Corp.
