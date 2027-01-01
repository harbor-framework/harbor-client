# Reference

## OrganizationsClient

### `client.organizations.get`

`GET /v1/organizations/{organization_id}`

**Parameters:**

- `organization_id` (required)

### `client.organizations.delete`

`DELETE /v1/organizations/{organization_id}`

**Parameters:**

- `organization_id` (required)
- `confirm_name` (required)

### `client.organizations.get_by_name`

`GET /v1/organizations/by-name/{name}`

**Parameters:**

- `name` (required)

### `client.organizations.leave`

`POST /v1/organizations/{organization_id}/leave`

**Parameters:**

- `organization_id` (required)

### `client.organizations.ensure`

`POST /v1/organizations`

## PackagesClient

### `client.packages.list_grants`

`GET /v1/packages/{organization_name}/{name}/grants`

**Parameters:**

- `organization_name` (required)
- `name` (required)

### `client.packages.create_grant`

`POST /v1/packages/{organization_name}/{name}/grants`

**Parameters:**

- `organization_name` (required)
- `name` (required)

### `client.packages.update_grant`

`PATCH /v1/packages/{organization_name}/{name}/grants/{grant_id}`

**Parameters:**

- `organization_name` (required)
- `name` (required)
- `grant_id` (required)

### `client.packages.delete_grant`

`DELETE /v1/packages/{organization_name}/{name}/grants/{grant_id}`

**Parameters:**

- `organization_name` (required)
- `name` (required)
- `grant_id` (required)
- `dry_run`

### `client.packages.set_visibility`

`PATCH /v1/packages/{organization_name}/{name}/visibility`

**Parameters:**

- `organization_name` (required)
- `name` (required)

### `client.packages.update_organization_access`

`PATCH /v1/packages/{organization_name}/{name}/access/organizations/{target_organization_id}`

**Parameters:**

- `organization_name` (required)
- `name` (required)
- `target_organization_id` (required)

### `client.packages.get_access`

`GET /v1/packages/{organization_name}/{name}/access`

**Parameters:**

- `organization_name` (required)
- `name` (required)

### `client.packages.get_version`

`GET /v1/packages/{organization_name}/{name}/versions/{ref}`

**Parameters:**

- `organization_name` (required)
- `name` (required)
- `ref` (required)
- `include_private_task_count`

### `client.packages.unpublish_version`

`DELETE /v1/packages/{organization_name}/{name}/versions/{ref}`

Deletes a version of a package the caller's organization owns, so its version can be published again. Only within 72 hours of publishing, and never the package's only version, a task version a dataset includes or a queued or running hosted trial uses, or a dataset version a leaderboard uses (409). A version tagged `latest` hands the tag to the newest remaining unyanked version.

**Parameters:**

- `organization_name` (required)
- `name` (required)
- `ref` (required)
- `version_id`

### `client.packages.get_version_manifest`

`GET /v1/packages/{organization_name}/{name}/versions/{ref}/manifest`

**Parameters:**

- `organization_name` (required)
- `name` (required)
- `ref` (required)

### `client.packages.list_version_files`

`GET /v1/packages/{organization_name}/{name}/versions/{ref}/files`

**Parameters:**

- `organization_name` (required)
- `name` (required)
- `ref` (required)
- `page_size`
- `cursor`

### `client.packages.list_tags`

`GET /v1/packages/{organization_name}/{name}/tags`

**Parameters:**

- `organization_name` (required)
- `name` (required)
- `page_size`
- `cursor`

### `client.packages.tag_version`

`PUT /v1/packages/{organization_name}/{name}/tags/{tag}`

**Parameters:**

- `organization_name` (required)
- `name` (required)
- `tag` (required)

### `client.packages.reserve_temporary_task`

`POST /v1/packages/reserve-temporary`

### `client.packages.get_private_task_count`

`GET /v1/packages/{organization_name}/{name}/private-task-count`

**Parameters:**

- `organization_name` (required)
- `name` (required)

### `client.packages.list_version_catalog`

`GET /v1/packages/versions`

**Parameters:**

- `type` (required)
- `page_size`
- `cursor`
- `organization_id`
- `include_yanked`

### `client.packages.list_share_links`

`GET /v1/packages/{organization_name}/{name}/share-links`

**Parameters:**

- `organization_name` (required)
- `name` (required)

### `client.packages.create_share_link`

`POST /v1/packages/{organization_name}/{name}/share-links`

**Parameters:**

- `organization_name` (required)
- `name_` (required)

### `client.packages.get_share_link`

`GET /v1/share-links/{link_id}`

**Parameters:**

- `link_id` (required)

### `client.packages.update_share_link`

`PATCH /v1/share-links/{link_id}`

**Parameters:**

- `link_id` (required)

### `client.packages.revoke_share_link`

`DELETE /v1/share-links/{link_id}`

**Parameters:**

- `link_id` (required)

### `client.packages.redeem_share_link`

`POST /v1/share-links/{link_id}/grants`

**Parameters:**

- `link_id` (required)

### `client.packages.get`

`GET /v1/packages/{organization_name}/{name}`

**Parameters:**

- `organization_name` (required)
- `name` (required)

### `client.packages.get_permissions`

`GET /v1/packages/{organization_name}/{name}/permissions`

**Parameters:**

- `organization_name` (required)
- `name` (required)
- `organization_id`

### `client.packages.list_versions`

`GET /v1/packages/{organization_name}/{name}/versions`

**Parameters:**

- `organization_name` (required)
- `name` (required)
- `page_size`
- `cursor`
- `include_yanked`

### `client.packages.download_archive`

`GET /v1/packages/versions/{version_id}/archive`

**Parameters:**

- `version_id` (required)
- `transfer_id`
- `dataset_version_id`

### `client.packages.download_file`

`GET /v1/packages/versions/{version_id}/files/{file}`

**Parameters:**

- `version_id` (required)
- `file` (required)
- `transfer_id`

## JobsClient

### `client.jobs.get_sharing`

`GET /v1/jobs/{job_id}/shares`

**Parameters:**

- `job_id` (required)

### `client.jobs.update_sharing`

`PATCH /v1/jobs/{job_id}/shares`

**Parameters:**

- `job_id` (required)

### `client.jobs.get_trial_status`

`GET /v1/jobs/{job_id}/trial-status`

**Parameters:**

- `job_id` (required)

### `client.jobs.get`

`GET /v1/jobs/{job_id}`

**Parameters:**

- `job_id` (required)
- `attempts`

### `client.jobs.rename`

`PATCH /v1/jobs/{job_id}`

**Parameters:**

- `job_id` (required)

### `client.jobs.get_artifact_download`

`GET /v1/jobs/{job_id}/artifacts`

**Parameters:**

- `job_id` (required)
- `artifact_type` (required)

### `client.jobs.submit`

`POST /v1/jobs/submit`

**Parameters:**

- `idempotency_key` (required)

### `client.jobs.delete`

`POST /v1/jobs/delete`

### `client.jobs.transfer`

`POST /v1/jobs/{job_id}/transfer`

**Parameters:**

- `job_id` (required)

### `client.jobs.copy`

`POST /v1/jobs/{source_job_id}/copy`

Copy the snapshot and its stored objects asynchronously. Use Idempotency-Key to retry without starting another copy after completion.

**Parameters:**

- `source_job_id` (required)
- `idempotency_key`

### `client.jobs.pause`

`POST /v1/jobs/{job_id}/pause`

**Parameters:**

- `job_id` (required)
- `idempotency_key` (required)

### `client.jobs.resume`

`POST /v1/jobs/{job_id}/resume`

**Parameters:**

- `job_id` (required)
- `idempotency_key` (required)

### `client.jobs.cancel`

`POST /v1/jobs/{job_id}/cancel`

**Parameters:**

- `job_id` (required)
- `idempotency_key` (required)

### `client.jobs.list`

`GET /v1/jobs`

**Parameters:**

- `task`
- `state`
- `name`
- `q`
- `agent_name`
- `agent_version`
- `model_name`
- `model_provider`
- `reasoning_effort`
- `source`
- `created_after`
- `created_before`
- `organization_id`
- `page_size`
- `cursor`
- `sort`

### `client.jobs.get_filters`

`GET /v1/jobs/filters`

**Parameters:**

- `field` (required)
- `task`
- `state`
- `name`
- `q`
- `agent_name`
- `agent_version`
- `model_name`
- `model_provider`
- `reasoning_effort`
- `source`
- `created_after`
- `created_before`
- `organization_id`
- `limit`

### `client.jobs.list_tasks`

`GET /v1/jobs/{job_id}/tasks`

**Parameters:**

- `job_id` (required)
- `page_size`
- `cursor`
- `search`
- `agents`
- `providers`
- `models`
- `tasks`
- `sort_by`
- `sort_order`

### `client.jobs.import_results`

`POST /v1/jobs/import`

### `client.jobs.list_outcomes`

`GET /v1/jobs/outcomes`

Returns complete matching rows with a soft target of 1000 trials per page. page_size caps rows (default 50, maximum 100). At least one whole row is returned when results remain, including rows exceeding the trial target. Continuation advances by rows actually returned and supports changing page_size. Optional page enables numbered navigation with exact pagination metadata in the same request; omit page when following a cursor. The authoritative database read has an eight-second execution budget scoped to this operation.

**Parameters:**

- `job_ids` (required)
- `page_size`
- `cursor`
- `page`
- `row_groups`
- `metric`
- `reward`
- `legend`
- `values`
- `min`
- `max`

### `client.jobs.get_overview`

`GET /v1/jobs/overview`

**Parameters:**

- `job_ids` (required)
- `force_combined`

### `client.jobs.get_comparison`

`GET /v1/jobs/comparisons`

**Parameters:**

- `job_ids` (required)

## TrialsClient

### `client.trials.get`

`GET /v1/trials/{trial_id}`

**Parameters:**

- `trial_id` (required)

### `client.trials.list`

`GET /v1/trials`

**Parameters:**

- `task`
- `state`
- `outcome`
- `option`
- `retried`
- `attempts`
- `error_type`
- `failed_only`
- `terminal`
- `name`
- `q`
- `agent_name`
- `agent_version`
- `model_name`
- `model_provider`
- `reasoning_effort`
- `source`
- `created_after`
- `created_before`
- `job_id`
- `job_ids`
- `collection_ids`
- `scope`
- `page_size`
- `cursor`
- `sort`
- `reward_key`
- `domain`
- `interface`
- `organization_id`
- `include_total`

### `client.trials.create`

`POST /v1/trials`

### `client.trials.get_filters`

`GET /v1/trials/filters`

**Parameters:**

- `field` (required)
- `task`
- `state`
- `outcome`
- `option`
- `retried`
- `attempts`
- `error_type`
- `failed_only`
- `terminal`
- `name`
- `q`
- `agent_name`
- `agent_version`
- `model_name`
- `model_provider`
- `reasoning_effort`
- `source`
- `created_after`
- `created_before`
- `job_id`
- `job_ids`
- `collection_ids`
- `scope`
- `limit`
- `domain`
- `interface`
- `organization_id`

### `client.trials.get_options`

`GET /v1/trials/options`

The agent option paths the matching trials set and how many trials have each value. Each path's values are counted under every filter except that path's own option selection. Requires job_id, job_ids or collection_ids.

**Parameters:**

- `task`
- `state`
- `outcome`
- `option`
- `retried`
- `attempts`
- `error_type`
- `failed_only`
- `terminal`
- `name`
- `q`
- `agent_name`
- `agent_version`
- `model_name`
- `model_provider`
- `reasoning_effort`
- `source`
- `created_after`
- `created_before`
- `job_id`
- `job_ids`
- `collection_ids`
- `limit`

### `client.trials.pause`

`POST /v1/trials/{trial_id}/pause`

Pause this trial. For an experimental snapshot trial, save a checkpoint and park the trial. Reuse the Idempotency-Key to retry the same operation.

**Parameters:**

- `trial_id` (required)
- `idempotency_key` (required)

### `client.trials.resume`

`POST /v1/trials/{trial_id}/resume`

Resume this trial. For an experimental snapshot trial, restore its durable pause checkpoint. Reuse the Idempotency-Key to retry the same operation.

**Parameters:**

- `trial_id` (required)
- `idempotency_key` (required)

### `client.trials.cancel_trials`

`POST /v1/trials/cancel`

Cancel trials asynchronously. Supply either explicit trial IDs or a job filter. Filters apply to the latest attempt of each trial before any other conditions.

**Parameters:**

- `idempotency_key`

### `client.trials.cancel`

`POST /v1/trials/{trial_id}/cancel`

Cancel this physical trial. Reusing the same Idempotency-Key does not reapply the command. force defaults to true; false lets a running attempt finish.

**Parameters:**

- `trial_id` (required)
- `idempotency_key` (required)

### `client.trials.retry`

`POST /v1/trials/{trial_id}/retry`

Retry this physical trial. Reusing the same Idempotency-Key does not reapply the command. The latest terminal attempt is required; replays return the originally created attempt ID.

**Parameters:**

- `trial_id` (required)
- `idempotency_key` (required)

### `client.trials.get_artifact_download`

`GET /v1/trials/{trial_id}/artifacts`

**Parameters:**

- `trial_id` (required)
- `artifact_type` (required)

### `client.trials.copy`

`POST /v1/trials/{source_trial_id}/copy`

Copy the snapshot and its stored objects asynchronously. Use Idempotency-Key to retry without starting another copy after completion.

**Parameters:**

- `source_trial_id` (required)
- `idempotency_key`

## RolloutsClient

### `client.rollouts.get`

`GET /v1/rollouts/{rollout_id}`

**Parameters:**

- `rollout_id` (required)

### `client.rollouts.list`

`GET /v1/rollouts`

**Parameters:**

- `task`
- `state`
- `outcome`
- `option`
- `retried`
- `attempts`
- `error_type`
- `failed_only`
- `terminal`
- `name`
- `q`
- `agent_name`
- `agent_version`
- `model_name`
- `model_provider`
- `reasoning_effort`
- `source`
- `created_after`
- `created_before`
- `job_id`
- `job_ids`
- `collection_ids`
- `scope`
- `page_size`
- `cursor`
- `sort`
- `reward_key`
- `domain`
- `interface`
- `include_total`

### `client.rollouts.get_filters`

`GET /v1/rollouts/filters`

**Parameters:**

- `field` (required)
- `task`
- `state`
- `outcome`
- `option`
- `retried`
- `attempts`
- `error_type`
- `failed_only`
- `terminal`
- `name`
- `q`
- `agent_name`
- `agent_version`
- `model_name`
- `model_provider`
- `reasoning_effort`
- `source`
- `created_after`
- `created_before`
- `job_id`
- `job_ids`
- `collection_ids`
- `scope`
- `limit`
- `domain`
- `interface`

### `client.rollouts.get_options`

`GET /v1/rollouts/options`

**Parameters:**

- `task`
- `state`
- `outcome`
- `option`
- `retried`
- `attempts`
- `error_type`
- `failed_only`
- `terminal`
- `name`
- `q`
- `agent_name`
- `agent_version`
- `model_name`
- `model_provider`
- `reasoning_effort`
- `source`
- `created_after`
- `created_before`
- `job_id`
- `job_ids`
- `collection_ids`
- `limit`

### `client.rollouts.pause`

`POST /v1/rollouts/{rollout_id}/pause`

Pause this physical rollout. Reusing the same Idempotency-Key does not reapply the command.

**Parameters:**

- `rollout_id` (required)
- `idempotency_key` (required)

### `client.rollouts.resume`

`POST /v1/rollouts/{rollout_id}/resume`

Resume this physical rollout. Reusing the same Idempotency-Key does not reapply the command.

**Parameters:**

- `rollout_id` (required)
- `idempotency_key` (required)

### `client.rollouts.cancel`

`POST /v1/rollouts/{rollout_id}/cancel`

Cancel this physical rollout. Reusing the same Idempotency-Key does not reapply the command. force defaults to true; false lets a running attempt finish.

**Parameters:**

- `rollout_id` (required)
- `idempotency_key` (required)

### `client.rollouts.retry`

`POST /v1/rollouts/{rollout_id}/retry`

Retry this physical rollout. Reusing the same Idempotency-Key does not reapply the command. The latest terminal attempt is required; replays return the originally created attempt ID.

**Parameters:**

- `rollout_id` (required)
- `idempotency_key` (required)

## CollectionsClient

### `client.collections.list`

`GET /v1/collections`

**Parameters:**

- `page_size`
- `cursor`
- `organization_id`
- `search`
- `sort_by`
- `sort_order`

### `client.collections.create`

`POST /v1/collections`

### `client.collections.list_trials`

`GET /v1/collections/{collection_id}/trials`

**Parameters:**

- `collection_id` (required)
- `page_size`
- `cursor`
- `search`
- `statuses`
- `sort_by`
- `sort_order`
- `scoring`

### `client.collections.update_trials`

`PATCH /v1/collections/{collection_id}/trials`

**Parameters:**

- `collection_id` (required)

### `client.collections.get`

`GET /v1/collections/{collection_id}`

**Parameters:**

- `collection_id` (required)

### `client.collections.update`

`PATCH /v1/collections/{collection_id}`

**Parameters:**

- `collection_id` (required)

### `client.collections.delete`

`DELETE /v1/collections/{collection_id}`

**Parameters:**

- `collection_id` (required)

### `client.collections.unfollow`

`POST /v1/collections/{collection_id}/following/remove`

**Parameters:**

- `collection_id` (required)

### `client.collections.share`

`PUT /v1/collections/{collection_id}/shares`

**Parameters:**

- `collection_id` (required)

### `client.collections.get_access`

`GET /v1/collections/{collection_id}/access`

**Parameters:**

- `collection_id` (required)

### `client.collections.update_access`

`PATCH /v1/collections/{collection_id}/access`

**Parameters:**

- `collection_id` (required)

### `client.collections.list_following`

`GET /v1/collections/{collection_id}/following`

**Parameters:**

- `collection_id` (required)
- `page_size`
- `cursor`
- `search`

### `client.collections.get_overview`

`GET /v1/collections/{collection_id}/overview`

**Parameters:**

- `collection_id` (required)
- `group_by`
- `scoring`

### `client.collections.get_summary`

`GET /v1/collections/{collection_id}/summary`

**Parameters:**

- `collection_id` (required)
- `scoring`

### `client.collections.list_manifest_entries`

`GET /v1/collections/{collection_id}/manifest`

**Parameters:**

- `collection_id` (required)
- `page_size`
- `cursor`

### `client.collections.list_outcomes`

`GET /v1/collections/{collection_id}/outcomes`

The Outcomes grid over a collection, with the same selection, cursor paging and response as jobs.listOutcomes. A numbered page is accepted on the HTTP request and cannot be combined with cursor; omit it when following next_cursor. Each logical trial contributes its newest member the caller can read (the summary's scoring=latest): attempt is 1 and n_attempts counts the caller's readable members of that trial. Fixed collections contribute their chosen attempts; live collections every eligible attempt of a followed trial. Members the caller cannot read contribute nothing; the collection summary reports how many are hidden. Not found when the collection is missing or not visible to the caller. The database read has an eight-second execution budget.

**Parameters:**

- `collection_id` (required)
- `page_size`
- `cursor`
- `row_groups`
- `metric`
- `reward`
- `legend`
- `values`
- `min`
- `max`

## AccountClient

### `client.account.get`

`GET /v1/account`

### `client.account.list_organization_memberships`

`GET /v1/account/organization-memberships`

**Parameters:**

- `page_size`
- `cursor`

## ApiKeysClient

### `client.api_keys.list`

`GET /v1/api-keys`

**Parameters:**

- `page_size`
- `cursor`

### `client.api_keys.create`

`POST /v1/api-keys`

Create a personal API key using a signed-in user session. Harbor API keys and exchanged API-key JWTs cannot create keys. The raw key is returned once. Do not retry an ambiguous creation response.

### `client.api_keys.revoke`

`POST /v1/api-keys/{key_id}/revoke`

**Parameters:**

- `key_id` (required)

## AgentsClient

### `client.agents.list`

`GET /v1/agents`

### `client.agents.get_options`

`GET /v1/agents/{name}/options`

**Parameters:**

- `name` (required)

## LeaderboardsClient

### `client.leaderboards.get`

`GET /v1/leaderboards/{leaderboard_id}`

**Parameters:**

- `leaderboard_id` (required)

### `client.leaderboards.update`

`PATCH /v1/leaderboards/{leaderboard_id}`

**Parameters:**

- `leaderboard_id` (required)

### `client.leaderboards.resolve`

`GET /v1/leaderboards/resolve`

**Parameters:**

- `package` (required)
- `name` (required)

### `client.leaderboards.get_row`

`GET /v1/leaderboards/rows/{row_id}`

**Parameters:**

- `row_id` (required)

### `client.leaderboards.list_rows`

`GET /v1/leaderboards/rows`

**Parameters:**

- `leaderboard_id`
- `package`
- `name`
- `page_size`
- `cursor`
- `row_ids`

### `client.leaderboards.list`

`GET /v1/leaderboards`

**Parameters:**

- `page_size`
- `cursor`
- `package`
- `dataset_version_id`

### `client.leaderboards.create`

`POST /v1/leaderboards`

### `client.leaderboards.list_trials`

`GET /v1/leaderboards/rows/{row_id}/trials`

**Parameters:**

- `row_id` (required)
- `page_size`
- `cursor`

### `client.leaderboards.get_default`

`GET /v1/dataset-versions/{dataset_version_id}/default-leaderboard`

**Parameters:**

- `dataset_version_id` (required)

### `client.leaderboards.check_publication`

`POST /v1/leaderboards/publications/check`

### `client.leaderboards.publish_job`

`POST /v1/leaderboards/publications`

### `client.leaderboards.get_publication`

`GET /v1/leaderboards/publications/{job_id}`

**Parameters:**

- `job_id` (required)

## SessionsClient

### `client.sessions.create`

`POST /v1/sessions`

**Parameters:**

- `session_id`

## SecretsClient

### `client.secrets.list`

`GET /v1/secrets`

**Parameters:**

- `organization_id`
- `job_id`
- `status_filter`
- `page_size`
- `cursor`
- `all_tags`

### `client.secrets.upsert`

`POST /v1/secrets`

### `client.secrets.revoke`

`POST /v1/secrets/revoke`

### `client.secrets.preflight`

`POST /v1/secrets/preflight`

### `client.secrets.list_registry_credentials`

`GET /v1/secrets/registry-credentials`

**Parameters:**

- `organization_id`
- `status_filter`
- `page_size`
- `cursor`

### `client.secrets.upsert_registry_credential`

`POST /v1/secrets/registry-credentials`

### `client.secrets.revoke_registry_credential`

`DELETE /v1/secrets/registry-credentials/{credential_id}`

**Parameters:**

- `credential_id` (required)
- `purge`

## StorageClient

### `client.storage.create_upload`

`POST /v1/storage/uploads`

### `client.storage.complete_upload`

`POST /v1/storage/uploads/{upload_id}/complete`

Queue upload verification and publication in the upload's organization. Poll for the receipt or error. Use Idempotency-Key to recover the same operation after completion.

**Parameters:**

- `upload_id` (required)
- `idempotency_key`

## OperationsClient

### `client.operations.get`

`GET /v1/operations/{id}`

**Parameters:**

- `id` (required)
- `organization_id` (required)

### `client.operations.delete`

`DELETE /v1/operations/{id}`

Forget the operation without cancelling the work.

**Parameters:**

- `id` (required)
- `organization_id` (required)

### `client.operations.list`

`GET /v1/operations`

**Parameters:**

- `organization_id` (required)
- `page_size`
- `page_token`

### `client.operations.cancel`

`POST /v1/operations/{id}/cancel`

Request cancellation. Once finalization begins the operation may still succeed.

**Parameters:**

- `id` (required)
- `organization_id` (required)
