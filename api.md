# Shared Types

```python
from knock_mapi.types import (
    MessageTypeBooleanField,
    MessageTypeButtonField,
    MessageTypeColorField,
    MessageTypeImageField,
    MessageTypeJsonField,
    MessageTypeListField,
    MessageTypeMarkdownField,
    MessageTypeMultiSelectField,
    MessageTypeNumberField,
    MessageTypeSelectField,
    MessageTypeTextField,
    MessageTypeTextareaField,
    MessageTypeURLField,
    PageInfo,
    RecipientReference,
)
```

# Templates

Types:

```python
from knock_mapi.types import (
    ChatTemplate,
    EmailTemplate,
    InAppFeedTemplate,
    PushTemplate,
    RequestTemplate,
    SMSTemplate,
    WebhookTemplate,
    TemplatePreviewResponse,
)
```

Methods:

- <code title="post /v1/templates/preview">client.templates.<a href="./src/knock_mapi/resources/templates.py">preview</a>(\*\*<a href="src/knock_mapi/types/template_preview_params.py">params</a>) -> <a href="./src/knock_mapi/types/template_preview_response.py">TemplatePreviewResponse</a></code>

# EmailLayouts

Types:

```python
from knock_mapi.types import (
    BrandingOverrides,
    EmailLayout,
    EmailLayoutRequest,
    EmailLayoutDeleteResponse,
    EmailLayoutDefaultResponse,
    EmailLayoutDiscardResponse,
    EmailLayoutPreviewResponse,
    EmailLayoutUnarchiveResponse,
    EmailLayoutUpsertResponse,
    EmailLayoutValidateResponse,
)
```

Methods:

- <code title="get /v1/email_layouts/{email_layout_key}">client.email_layouts.<a href="./src/knock_mapi/resources/email_layouts.py">retrieve</a>(email_layout_key, \*\*<a href="src/knock_mapi/types/email_layout_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/email_layout.py">EmailLayout</a></code>
- <code title="get /v1/email_layouts">client.email_layouts.<a href="./src/knock_mapi/resources/email_layouts.py">list</a>(\*\*<a href="src/knock_mapi/types/email_layout_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/email_layout.py">SyncEntriesCursor[EmailLayout]</a></code>
- <code title="delete /v1/email_layouts/{email_layout_key}">client.email_layouts.<a href="./src/knock_mapi/resources/email_layouts.py">delete</a>(email_layout_key, \*\*<a href="src/knock_mapi/types/email_layout_delete_params.py">params</a>) -> <a href="./src/knock_mapi/types/email_layout_delete_response.py">EmailLayoutDeleteResponse</a></code>
- <code title="put /v1/email_layouts/{email_layout_key}/default">client.email_layouts.<a href="./src/knock_mapi/resources/email_layouts.py">default</a>(email_layout_key, \*\*<a href="src/knock_mapi/types/email_layout_default_params.py">params</a>) -> <a href="./src/knock_mapi/types/email_layout_default_response.py">EmailLayoutDefaultResponse</a></code>
- <code title="put /v1/email_layouts/{email_layout_key}/discard">client.email_layouts.<a href="./src/knock_mapi/resources/email_layouts.py">discard</a>(email_layout_key, \*\*<a href="src/knock_mapi/types/email_layout_discard_params.py">params</a>) -> <a href="./src/knock_mapi/types/email_layout_discard_response.py">EmailLayoutDiscardResponse</a></code>
- <code title="post /v1/email_layouts/preview">client.email_layouts.<a href="./src/knock_mapi/resources/email_layouts.py">preview</a>(\*\*<a href="src/knock_mapi/types/email_layout_preview_params.py">params</a>) -> <a href="./src/knock_mapi/types/email_layout_preview_response.py">EmailLayoutPreviewResponse</a></code>
- <code title="put /v1/email_layouts/{email_layout_key}/unarchive">client.email_layouts.<a href="./src/knock_mapi/resources/email_layouts.py">unarchive</a>(email_layout_key, \*\*<a href="src/knock_mapi/types/email_layout_unarchive_params.py">params</a>) -> <a href="./src/knock_mapi/types/email_layout_unarchive_response.py">EmailLayoutUnarchiveResponse</a></code>
- <code title="put /v1/email_layouts/{email_layout_key}">client.email_layouts.<a href="./src/knock_mapi/resources/email_layouts.py">upsert</a>(email_layout_key, \*\*<a href="src/knock_mapi/types/email_layout_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/email_layout_upsert_response.py">EmailLayoutUpsertResponse</a></code>
- <code title="put /v1/email_layouts/{email_layout_key}/validate">client.email_layouts.<a href="./src/knock_mapi/resources/email_layouts.py">validate</a>(email_layout_key, \*\*<a href="src/knock_mapi/types/email_layout_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/email_layout_validate_response.py">EmailLayoutValidateResponse</a></code>

# Commits

Types:

```python
from knock_mapi.types import (
    Commit,
    PromoteGroup,
    CommitCommitAllResponse,
    CommitPromoteAllResponse,
    CommitPromoteOneResponse,
    CommitRevertResponse,
)
```

Methods:

- <code title="get /v1/commits/{id}">client.commits.<a href="./src/knock_mapi/resources/commits.py">retrieve</a>(id) -> <a href="./src/knock_mapi/types/commit.py">Commit</a></code>
- <code title="get /v1/commits">client.commits.<a href="./src/knock_mapi/resources/commits.py">list</a>(\*\*<a href="src/knock_mapi/types/commit_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/commit.py">SyncEntriesCursor[Commit]</a></code>
- <code title="put /v1/commits">client.commits.<a href="./src/knock_mapi/resources/commits.py">commit_all</a>(\*\*<a href="src/knock_mapi/types/commit_commit_all_params.py">params</a>) -> <a href="./src/knock_mapi/types/commit_commit_all_response.py">CommitCommitAllResponse</a></code>
- <code title="put /v1/commits/promote">client.commits.<a href="./src/knock_mapi/resources/commits.py">promote_all</a>(\*\*<a href="src/knock_mapi/types/commit_promote_all_params.py">params</a>) -> <a href="./src/knock_mapi/types/commit_promote_all_response.py">CommitPromoteAllResponse</a></code>
- <code title="put /v1/commits/{id}/promote">client.commits.<a href="./src/knock_mapi/resources/commits.py">promote_one</a>(id) -> <a href="./src/knock_mapi/types/commit_promote_one_response.py">CommitPromoteOneResponse</a></code>
- <code title="put /v1/commits/{id}/revert">client.commits.<a href="./src/knock_mapi/resources/commits.py">revert</a>(id, \*\*<a href="src/knock_mapi/types/commit_revert_params.py">params</a>) -> <a href="./src/knock_mapi/types/commit_revert_response.py">CommitRevertResponse</a></code>

# Partials

Types:

```python
from knock_mapi.types import (
    Partial,
    PartialRequest,
    PartialDeleteResponse,
    PartialDiscardResponse,
    PartialPreviewResponse,
    PartialUnarchiveResponse,
    PartialUpsertResponse,
    PartialValidateResponse,
)
```

Methods:

- <code title="get /v1/partials/{partial_key}">client.partials.<a href="./src/knock_mapi/resources/partials.py">retrieve</a>(partial_key, \*\*<a href="src/knock_mapi/types/partial_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/partial.py">Partial</a></code>
- <code title="get /v1/partials">client.partials.<a href="./src/knock_mapi/resources/partials.py">list</a>(\*\*<a href="src/knock_mapi/types/partial_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/partial.py">SyncEntriesCursor[Partial]</a></code>
- <code title="delete /v1/partials/{partial_key}">client.partials.<a href="./src/knock_mapi/resources/partials.py">delete</a>(partial_key, \*\*<a href="src/knock_mapi/types/partial_delete_params.py">params</a>) -> <a href="./src/knock_mapi/types/partial_delete_response.py">PartialDeleteResponse</a></code>
- <code title="put /v1/partials/{partial_key}/discard">client.partials.<a href="./src/knock_mapi/resources/partials.py">discard</a>(partial_key, \*\*<a href="src/knock_mapi/types/partial_discard_params.py">params</a>) -> <a href="./src/knock_mapi/types/partial_discard_response.py">PartialDiscardResponse</a></code>
- <code title="post /v1/partials/preview">client.partials.<a href="./src/knock_mapi/resources/partials.py">preview</a>(\*\*<a href="src/knock_mapi/types/partial_preview_params.py">params</a>) -> <a href="./src/knock_mapi/types/partial_preview_response.py">PartialPreviewResponse</a></code>
- <code title="put /v1/partials/{partial_key}/unarchive">client.partials.<a href="./src/knock_mapi/resources/partials.py">unarchive</a>(partial_key, \*\*<a href="src/knock_mapi/types/partial_unarchive_params.py">params</a>) -> <a href="./src/knock_mapi/types/partial_unarchive_response.py">PartialUnarchiveResponse</a></code>
- <code title="put /v1/partials/{partial_key}">client.partials.<a href="./src/knock_mapi/resources/partials.py">upsert</a>(partial_key, \*\*<a href="src/knock_mapi/types/partial_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/partial_upsert_response.py">PartialUpsertResponse</a></code>
- <code title="put /v1/partials/{partial_key}/validate">client.partials.<a href="./src/knock_mapi/resources/partials.py">validate</a>(partial_key, \*\*<a href="src/knock_mapi/types/partial_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/partial_validate_response.py">PartialValidateResponse</a></code>

# Translations

Types:

```python
from knock_mapi.types import (
    Translation,
    TranslationRequest,
    TranslationRetrieveResponse,
    TranslationDeleteResponse,
    TranslationDiscardResponse,
    TranslationUnarchiveResponse,
    TranslationUpsertResponse,
    TranslationValidateResponse,
)
```

Methods:

- <code title="get /v1/translations/{locale_code}">client.translations.<a href="./src/knock_mapi/resources/translations.py">retrieve</a>(locale_code, \*\*<a href="src/knock_mapi/types/translation_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/translation_retrieve_response.py">TranslationRetrieveResponse</a></code>
- <code title="get /v1/translations">client.translations.<a href="./src/knock_mapi/resources/translations.py">list</a>(\*\*<a href="src/knock_mapi/types/translation_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/translation.py">SyncEntriesCursor[Translation]</a></code>
- <code title="delete /v1/translations/{locale_code}">client.translations.<a href="./src/knock_mapi/resources/translations.py">delete</a>(locale_code, \*\*<a href="src/knock_mapi/types/translation_delete_params.py">params</a>) -> <a href="./src/knock_mapi/types/translation_delete_response.py">TranslationDeleteResponse</a></code>
- <code title="put /v1/translations/{locale_code}/discard">client.translations.<a href="./src/knock_mapi/resources/translations.py">discard</a>(locale_code, \*\*<a href="src/knock_mapi/types/translation_discard_params.py">params</a>) -> <a href="./src/knock_mapi/types/translation_discard_response.py">TranslationDiscardResponse</a></code>
- <code title="put /v1/translations/{locale_code}/unarchive">client.translations.<a href="./src/knock_mapi/resources/translations.py">unarchive</a>(locale_code, \*\*<a href="src/knock_mapi/types/translation_unarchive_params.py">params</a>) -> <a href="./src/knock_mapi/types/translation_unarchive_response.py">TranslationUnarchiveResponse</a></code>
- <code title="put /v1/translations/{locale_code}">client.translations.<a href="./src/knock_mapi/resources/translations.py">upsert</a>(locale_code, \*\*<a href="src/knock_mapi/types/translation_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/translation_upsert_response.py">TranslationUpsertResponse</a></code>
- <code title="put /v1/translations/{locale_code}/validate">client.translations.<a href="./src/knock_mapi/resources/translations.py">validate</a>(locale_code, \*\*<a href="src/knock_mapi/types/translation_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/translation_validate_response.py">TranslationValidateResponse</a></code>

# Workflows

Types:

```python
from knock_mapi.types import (
    AnalyticsEngagement,
    Condition,
    ConditionGroup,
    ConditionGroupAllMatch,
    Duration,
    ExitCriteriaItems,
    InlineIdentifyUserRequest,
    SendWindow,
    Workflow,
    WorkflowAIAgentStep,
    WorkflowBatchStep,
    WorkflowBranchStep,
    WorkflowChatStep,
    WorkflowDelayStep,
    WorkflowEmailStep,
    WorkflowFetchStep,
    WorkflowInAppFeedStep,
    WorkflowInAppGuideStep,
    WorkflowPushStep,
    WorkflowRandomCohortStep,
    WorkflowRandomCohortStepBranch,
    WorkflowRequest,
    WorkflowRunCounts,
    WorkflowSMSStep,
    WorkflowStep,
    WorkflowThrottleStep,
    WorkflowTriggerEvents,
    WorkflowTriggerWorkflowStep,
    WorkflowUpdateDataStep,
    WorkflowUpdateObjectStep,
    WorkflowUpdateTenantStep,
    WorkflowUpdateUserStep,
    WorkflowWebhookStep,
    WorkflowRetrieveResponse,
    WorkflowDeleteResponse,
    WorkflowActivateResponse,
    WorkflowAnalyticsResponse,
    WorkflowDiscardResponse,
    WorkflowRunResponse,
    WorkflowUnarchiveResponse,
    WorkflowUpsertResponse,
    WorkflowValidateResponse,
)
```

Methods:

- <code title="get /v1/workflows/{workflow_key}">client.workflows.<a href="./src/knock_mapi/resources/workflows/workflows.py">retrieve</a>(workflow_key, \*\*<a href="src/knock_mapi/types/workflow_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/workflow_retrieve_response.py">WorkflowRetrieveResponse</a></code>
- <code title="get /v1/workflows">client.workflows.<a href="./src/knock_mapi/resources/workflows/workflows.py">list</a>(\*\*<a href="src/knock_mapi/types/workflow_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/workflow.py">SyncEntriesCursor[Workflow]</a></code>
- <code title="delete /v1/workflows/{workflow_key}">client.workflows.<a href="./src/knock_mapi/resources/workflows/workflows.py">delete</a>(workflow_key, \*\*<a href="src/knock_mapi/types/workflow_delete_params.py">params</a>) -> <a href="./src/knock_mapi/types/workflow_delete_response.py">WorkflowDeleteResponse</a></code>
- <code title="put /v1/workflows/{workflow_key}/activate">client.workflows.<a href="./src/knock_mapi/resources/workflows/workflows.py">activate</a>(workflow_key, \*\*<a href="src/knock_mapi/types/workflow_activate_params.py">params</a>) -> <a href="./src/knock_mapi/types/workflow_activate_response.py">WorkflowActivateResponse</a></code>
- <code title="get /v1/workflows/{workflow_key}/analytics">client.workflows.<a href="./src/knock_mapi/resources/workflows/workflows.py">analytics</a>(workflow_key, \*\*<a href="src/knock_mapi/types/workflow_analytics_params.py">params</a>) -> <a href="./src/knock_mapi/types/workflow_analytics_response.py">WorkflowAnalyticsResponse</a></code>
- <code title="put /v1/workflows/{workflow_key}/discard">client.workflows.<a href="./src/knock_mapi/resources/workflows/workflows.py">discard</a>(workflow_key, \*\*<a href="src/knock_mapi/types/workflow_discard_params.py">params</a>) -> <a href="./src/knock_mapi/types/workflow_discard_response.py">WorkflowDiscardResponse</a></code>
- <code title="put /v1/workflows/{workflow_key}/run">client.workflows.<a href="./src/knock_mapi/resources/workflows/workflows.py">run</a>(workflow_key, \*\*<a href="src/knock_mapi/types/workflow_run_params.py">params</a>) -> <a href="./src/knock_mapi/types/workflow_run_response.py">WorkflowRunResponse</a></code>
- <code title="put /v1/workflows/{workflow_key}/unarchive">client.workflows.<a href="./src/knock_mapi/resources/workflows/workflows.py">unarchive</a>(workflow_key, \*\*<a href="src/knock_mapi/types/workflow_unarchive_params.py">params</a>) -> <a href="./src/knock_mapi/types/workflow_unarchive_response.py">WorkflowUnarchiveResponse</a></code>
- <code title="put /v1/workflows/{workflow_key}">client.workflows.<a href="./src/knock_mapi/resources/workflows/workflows.py">upsert</a>(workflow_key, \*\*<a href="src/knock_mapi/types/workflow_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/workflow_upsert_response.py">WorkflowUpsertResponse</a></code>
- <code title="put /v1/workflows/{workflow_key}/validate">client.workflows.<a href="./src/knock_mapi/resources/workflows/workflows.py">validate</a>(workflow_key, \*\*<a href="src/knock_mapi/types/workflow_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/workflow_validate_response.py">WorkflowValidateResponse</a></code>

## Steps

Types:

```python
from knock_mapi.types.workflows import StepPreviewTemplateResponse
```

Methods:

- <code title="post /v1/workflows/{workflow_key}/steps/{step_ref}/preview_template">client.workflows.steps.<a href="./src/knock_mapi/resources/workflows/steps.py">preview_template</a>(step_ref, \*, workflow_key, \*\*<a href="src/knock_mapi/types/workflows/step_preview_template_params.py">params</a>) -> <a href="./src/knock_mapi/types/workflows/step_preview_template_response.py">StepPreviewTemplateResponse</a></code>

# MessageTypes

Types:

```python
from knock_mapi.types import (
    MessageType,
    MessageTypeRequest,
    MessageTypeVariant,
    MessageTypeDeleteResponse,
    MessageTypeDiscardResponse,
    MessageTypeUnarchiveResponse,
    MessageTypeUpsertResponse,
    MessageTypeValidateResponse,
)
```

Methods:

- <code title="get /v1/message_types/{message_type_key}">client.message_types.<a href="./src/knock_mapi/resources/message_types.py">retrieve</a>(message_type_key, \*\*<a href="src/knock_mapi/types/message_type_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/message_type.py">MessageType</a></code>
- <code title="get /v1/message_types">client.message_types.<a href="./src/knock_mapi/resources/message_types.py">list</a>(\*\*<a href="src/knock_mapi/types/message_type_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/message_type.py">SyncEntriesCursor[MessageType]</a></code>
- <code title="delete /v1/message_types/{message_type_key}">client.message_types.<a href="./src/knock_mapi/resources/message_types.py">delete</a>(message_type_key, \*\*<a href="src/knock_mapi/types/message_type_delete_params.py">params</a>) -> <a href="./src/knock_mapi/types/message_type_delete_response.py">MessageTypeDeleteResponse</a></code>
- <code title="put /v1/message_types/{message_type_key}/discard">client.message_types.<a href="./src/knock_mapi/resources/message_types.py">discard</a>(message_type_key, \*\*<a href="src/knock_mapi/types/message_type_discard_params.py">params</a>) -> <a href="./src/knock_mapi/types/message_type_discard_response.py">MessageTypeDiscardResponse</a></code>
- <code title="put /v1/message_types/{message_type_key}/unarchive">client.message_types.<a href="./src/knock_mapi/resources/message_types.py">unarchive</a>(message_type_key, \*\*<a href="src/knock_mapi/types/message_type_unarchive_params.py">params</a>) -> <a href="./src/knock_mapi/types/message_type_unarchive_response.py">MessageTypeUnarchiveResponse</a></code>
- <code title="put /v1/message_types/{message_type_key}">client.message_types.<a href="./src/knock_mapi/resources/message_types.py">upsert</a>(message_type_key, \*\*<a href="src/knock_mapi/types/message_type_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/message_type_upsert_response.py">MessageTypeUpsertResponse</a></code>
- <code title="put /v1/message_types/{message_type_key}/validate">client.message_types.<a href="./src/knock_mapi/resources/message_types.py">validate</a>(message_type_key, \*\*<a href="src/knock_mapi/types/message_type_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/message_type_validate_response.py">MessageTypeValidateResponse</a></code>

# Auth

Types:

```python
from knock_mapi.types import AuthVerifyResponse
```

Methods:

- <code title="get /v1/whoami">client.auth.<a href="./src/knock_mapi/resources/auth.py">verify</a>() -> <a href="./src/knock_mapi/types/auth_verify_response.py">AuthVerifyResponse</a></code>

# APIKeys

Types:

```python
from knock_mapi.types import APIKey, APIKeyExchangeResponse
```

Methods:

- <code title="post /v1/api_keys">client.api_keys.<a href="./src/knock_mapi/resources/api_keys.py">create</a>(\*\*<a href="src/knock_mapi/types/api_key_create_params.py">params</a>) -> <a href="./src/knock_mapi/types/api_key.py">APIKey</a></code>
- <code title="get /v1/api_keys">client.api_keys.<a href="./src/knock_mapi/resources/api_keys.py">list</a>(\*\*<a href="src/knock_mapi/types/api_key_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/api_key.py">SyncEntriesCursor[APIKey]</a></code>
- <code title="delete /v1/api_keys/{id}">client.api_keys.<a href="./src/knock_mapi/resources/api_keys.py">delete</a>(id, \*\*<a href="src/knock_mapi/types/api_key_delete_params.py">params</a>) -> None</code>
- <code title="post /v1/api_keys/exchange">client.api_keys.<a href="./src/knock_mapi/resources/api_keys.py">exchange</a>(\*\*<a href="src/knock_mapi/types/api_key_exchange_params.py">params</a>) -> <a href="./src/knock_mapi/types/api_key_exchange_response.py">APIKeyExchangeResponse</a></code>

# ChannelGroups

Types:

```python
from knock_mapi.types import ChannelGroup, ChannelGroupRule, ChannelGroupUpsertResponse
```

Methods:

- <code title="get /v1/channel_groups/{channel_group_key}">client.channel_groups.<a href="./src/knock_mapi/resources/channel_groups.py">retrieve</a>(channel_group_key) -> <a href="./src/knock_mapi/types/channel_group.py">ChannelGroup</a></code>
- <code title="get /v1/channel_groups">client.channel_groups.<a href="./src/knock_mapi/resources/channel_groups.py">list</a>(\*\*<a href="src/knock_mapi/types/channel_group_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/channel_group.py">SyncEntriesCursor[ChannelGroup]</a></code>
- <code title="delete /v1/channel_groups/{channel_group_key}">client.channel_groups.<a href="./src/knock_mapi/resources/channel_groups.py">delete</a>(channel_group_key) -> None</code>
- <code title="put /v1/channel_groups/{channel_group_key}">client.channel_groups.<a href="./src/knock_mapi/resources/channel_groups.py">upsert</a>(channel_group_key, \*\*<a href="src/knock_mapi/types/channel_group_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/channel_group_upsert_response.py">ChannelGroupUpsertResponse</a></code>

# Channels

Types:

```python
from knock_mapi.types import (
    Channel,
    ChannelEnvironmentSettings,
    ChannelRequest,
    ChatChannelSettings,
    EmailChannelSettings,
    InAppFeedChannelSettings,
    PushChannelSettings,
    SMSChannelSettings,
    ChannelUpdateResponse,
    ChannelAnalyticsResponse,
    ChannelValidateResponse,
)
```

Methods:

- <code title="get /v1/channels/{channel_key}">client.channels.<a href="./src/knock_mapi/resources/channels.py">retrieve</a>(channel_key) -> <a href="./src/knock_mapi/types/channel.py">Channel</a></code>
- <code title="put /v1/channels/{channel_key}">client.channels.<a href="./src/knock_mapi/resources/channels.py">update</a>(channel_key, \*\*<a href="src/knock_mapi/types/channel_update_params.py">params</a>) -> <a href="./src/knock_mapi/types/channel_update_response.py">ChannelUpdateResponse</a></code>
- <code title="get /v1/channels">client.channels.<a href="./src/knock_mapi/resources/channels.py">list</a>(\*\*<a href="src/knock_mapi/types/channel_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/channel.py">SyncEntriesCursor[Channel]</a></code>
- <code title="delete /v1/channels/{channel_key}">client.channels.<a href="./src/knock_mapi/resources/channels.py">delete</a>(channel_key) -> None</code>
- <code title="get /v1/channels/{channel_key}/analytics">client.channels.<a href="./src/knock_mapi/resources/channels.py">analytics</a>(channel_key, \*\*<a href="src/knock_mapi/types/channel_analytics_params.py">params</a>) -> <a href="./src/knock_mapi/types/channel_analytics_response.py">ChannelAnalyticsResponse</a></code>
- <code title="put /v1/channels/{channel_key}/validate">client.channels.<a href="./src/knock_mapi/resources/channels.py">validate</a>(channel_key, \*\*<a href="src/knock_mapi/types/channel_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/channel_validate_response.py">ChannelValidateResponse</a></code>

# Members

Types:

```python
from knock_mapi.types import Member, MemberUser
```

Methods:

- <code title="get /v1/members/{id}">client.members.<a href="./src/knock_mapi/resources/members.py">retrieve</a>(id) -> <a href="./src/knock_mapi/types/member.py">Member</a></code>
- <code title="get /v1/members">client.members.<a href="./src/knock_mapi/resources/members.py">list</a>(\*\*<a href="src/knock_mapi/types/member_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/member.py">SyncEntriesCursor[Member]</a></code>
- <code title="delete /v1/members/{id}">client.members.<a href="./src/knock_mapi/resources/members.py">delete</a>(id) -> None</code>

# DataSources

Types:

```python
from knock_mapi.types import (
    Source,
    SourceEnvironmentSettings,
    SourceEvent,
    SourceEventActionMapping,
    SourceEventsResponse,
    SourceLog,
    SourceLogAction,
    SourceLogsResponse,
    SourcePreprocessScript,
    SourceProviderResponse,
    SourceProvidersResponse,
    SourceRehearseRequest,
    SourceRehearseResponse,
    SourceRequest,
    SourceStatusResponse,
    SourcesResponse,
    DataSourceUpsertResponse,
)
```

Methods:

- <code title="get /v1/sources/{key}">client.data_sources.<a href="./src/knock_mapi/resources/data_sources.py">retrieve</a>(key, \*\*<a href="src/knock_mapi/types/data_source_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/source.py">Source</a></code>
- <code title="delete /v1/sources/{key}">client.data_sources.<a href="./src/knock_mapi/resources/data_sources.py">delete</a>(key, \*\*<a href="src/knock_mapi/types/data_source_delete_params.py">params</a>) -> None</code>
- <code title="get /v1/sources/{key}/events">client.data_sources.<a href="./src/knock_mapi/resources/data_sources.py">list_events</a>(key, \*\*<a href="src/knock_mapi/types/data_source_list_events_params.py">params</a>) -> <a href="./src/knock_mapi/types/source_events_response.py">SourceEventsResponse</a></code>
- <code title="get /v1/sources/{key}/logs">client.data_sources.<a href="./src/knock_mapi/resources/data_sources.py">list_logs</a>(key, \*\*<a href="src/knock_mapi/types/data_source_list_logs_params.py">params</a>) -> <a href="./src/knock_mapi/types/source_log.py">SyncEntriesCursor[SourceLog]</a></code>
- <code title="get /v1/source_providers">client.data_sources.<a href="./src/knock_mapi/resources/data_sources.py">list_providers</a>() -> <a href="./src/knock_mapi/types/source_providers_response.py">SourceProvidersResponse</a></code>
- <code title="get /v1/sources">client.data_sources.<a href="./src/knock_mapi/resources/data_sources.py">list_sources</a>(\*\*<a href="src/knock_mapi/types/data_source_list_sources_params.py">params</a>) -> <a href="./src/knock_mapi/types/sources_response.py">SourcesResponse</a></code>
- <code title="post /v1/sources/{key}/rehearse">client.data_sources.<a href="./src/knock_mapi/resources/data_sources.py">rehearse</a>(key, \*\*<a href="src/knock_mapi/types/data_source_rehearse_params.py">params</a>) -> <a href="./src/knock_mapi/types/source_rehearse_response.py">SourceRehearseResponse</a></code>
- <code title="get /v1/source_providers/{key}">client.data_sources.<a href="./src/knock_mapi/resources/data_sources.py">retrieve_provider</a>(key, \*\*<a href="src/knock_mapi/types/data_source_retrieve_provider_params.py">params</a>) -> <a href="./src/knock_mapi/types/source_provider_response.py">SourceProviderResponse</a></code>
- <code title="get /v1/sources/{key}/status">client.data_sources.<a href="./src/knock_mapi/resources/data_sources.py">retrieve_status</a>(key, \*\*<a href="src/knock_mapi/types/data_source_retrieve_status_params.py">params</a>) -> <a href="./src/knock_mapi/types/source_status_response.py">SourceStatusResponse</a></code>
- <code title="put /v1/sources/{key}">client.data_sources.<a href="./src/knock_mapi/resources/data_sources.py">upsert</a>(key, \*\*<a href="src/knock_mapi/types/data_source_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/data_source_upsert_response.py">DataSourceUpsertResponse</a></code>

# Environments

Types:

```python
from knock_mapi.types import Environment
```

Methods:

- <code title="post /v1/environments">client.environments.<a href="./src/knock_mapi/resources/environments/environments.py">create</a>(\*\*<a href="src/knock_mapi/types/environment_create_params.py">params</a>) -> <a href="./src/knock_mapi/types/environment.py">Environment</a></code>
- <code title="get /v1/environments/{environment_slug}">client.environments.<a href="./src/knock_mapi/resources/environments/environments.py">retrieve</a>(environment_slug) -> <a href="./src/knock_mapi/types/environment.py">Environment</a></code>
- <code title="put /v1/environments/{environment_slug}">client.environments.<a href="./src/knock_mapi/resources/environments/environments.py">update</a>(environment_slug, \*\*<a href="src/knock_mapi/types/environment_update_params.py">params</a>) -> <a href="./src/knock_mapi/types/environment.py">Environment</a></code>
- <code title="get /v1/environments">client.environments.<a href="./src/knock_mapi/resources/environments/environments.py">list</a>(\*\*<a href="src/knock_mapi/types/environment_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/environment.py">SyncEntriesCursor[Environment]</a></code>
- <code title="delete /v1/environments/{environment_slug}">client.environments.<a href="./src/knock_mapi/resources/environments/environments.py">delete</a>(environment_slug) -> None</code>

## Defaults

Types:

```python
from knock_mapi.types.environments import EnvironmentDefaults, EnvironmentDefaultsPreferenceSet
```

Methods:

- <code title="put /v1/environments/{environment_slug}/defaults">client.environments.defaults.<a href="./src/knock_mapi/resources/environments/defaults.py">update</a>(environment_slug, \*\*<a href="src/knock_mapi/types/environments/default_update_params.py">params</a>) -> <a href="./src/knock_mapi/types/environments/environment_defaults.py">EnvironmentDefaults</a></code>
- <code title="get /v1/environments/{environment_slug}/defaults">client.environments.defaults.<a href="./src/knock_mapi/resources/environments/defaults.py">list</a>(environment_slug) -> <a href="./src/knock_mapi/types/environments/environment_defaults.py">EnvironmentDefaults</a></code>

# Variables

Types:

```python
from knock_mapi.types import Variable
```

Methods:

- <code title="get /v1/variables/{key}">client.variables.<a href="./src/knock_mapi/resources/variables.py">retrieve</a>(key) -> <a href="./src/knock_mapi/types/variable.py">Variable</a></code>
- <code title="get /v1/variables">client.variables.<a href="./src/knock_mapi/resources/variables.py">list</a>(\*\*<a href="src/knock_mapi/types/variable_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/variable.py">SyncEntriesCursor[Variable]</a></code>
- <code title="delete /v1/variables/{key}">client.variables.<a href="./src/knock_mapi/resources/variables.py">delete</a>(key, \*\*<a href="src/knock_mapi/types/variable_delete_params.py">params</a>) -> None</code>
- <code title="put /v1/variables/{key}">client.variables.<a href="./src/knock_mapi/resources/variables.py">upsert</a>(key, \*\*<a href="src/knock_mapi/types/variable_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/variable.py">Variable</a></code>

# Guides

Types:

```python
from knock_mapi.types import (
    Guide,
    GuideActivationURLPattern,
    GuideActivationURLRule,
    GuideRequest,
    GuideStep,
    GuideActivateResponse,
    GuideAnalyticsResponse,
    GuideArchiveResponse,
    GuideDiscardResponse,
    GuideUnarchiveResponse,
    GuideUpsertResponse,
    GuideValidateResponse,
)
```

Methods:

- <code title="get /v1/guides/{guide_key}">client.guides.<a href="./src/knock_mapi/resources/guides.py">retrieve</a>(guide_key, \*\*<a href="src/knock_mapi/types/guide_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide.py">Guide</a></code>
- <code title="get /v1/guides">client.guides.<a href="./src/knock_mapi/resources/guides.py">list</a>(\*\*<a href="src/knock_mapi/types/guide_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide.py">SyncEntriesCursor[Guide]</a></code>
- <code title="put /v1/guides/{guide_key}/activate">client.guides.<a href="./src/knock_mapi/resources/guides.py">activate</a>(guide_key, \*\*<a href="src/knock_mapi/types/guide_activate_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide_activate_response.py">GuideActivateResponse</a></code>
- <code title="get /v1/guides/{guide_key}/analytics">client.guides.<a href="./src/knock_mapi/resources/guides.py">analytics</a>(guide_key, \*\*<a href="src/knock_mapi/types/guide_analytics_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide_analytics_response.py">GuideAnalyticsResponse</a></code>
- <code title="delete /v1/guides/{guide_key}">client.guides.<a href="./src/knock_mapi/resources/guides.py">archive</a>(guide_key, \*\*<a href="src/knock_mapi/types/guide_archive_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide_archive_response.py">GuideArchiveResponse</a></code>
- <code title="put /v1/guides/{guide_key}/discard">client.guides.<a href="./src/knock_mapi/resources/guides.py">discard</a>(guide_key, \*\*<a href="src/knock_mapi/types/guide_discard_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide_discard_response.py">GuideDiscardResponse</a></code>
- <code title="put /v1/guides/{guide_key}/unarchive">client.guides.<a href="./src/knock_mapi/resources/guides.py">unarchive</a>(guide_key, \*\*<a href="src/knock_mapi/types/guide_unarchive_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide_unarchive_response.py">GuideUnarchiveResponse</a></code>
- <code title="put /v1/guides/{guide_key}">client.guides.<a href="./src/knock_mapi/resources/guides.py">upsert</a>(guide_key, \*\*<a href="src/knock_mapi/types/guide_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide_upsert_response.py">GuideUpsertResponse</a></code>
- <code title="put /v1/guides/{guide_key}/validate">client.guides.<a href="./src/knock_mapi/resources/guides.py">validate</a>(guide_key, \*\*<a href="src/knock_mapi/types/guide_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide_validate_response.py">GuideValidateResponse</a></code>

# Branches

Types:

```python
from knock_mapi.types import Branch
```

Methods:

- <code title="post /v1/branches/{branch_slug}">client.branches.<a href="./src/knock_mapi/resources/branches.py">create</a>(branch_slug, \*\*<a href="src/knock_mapi/types/branch_create_params.py">params</a>) -> <a href="./src/knock_mapi/types/branch.py">Branch</a></code>
- <code title="get /v1/branches/{branch_slug}">client.branches.<a href="./src/knock_mapi/resources/branches.py">retrieve</a>(branch_slug, \*\*<a href="src/knock_mapi/types/branch_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/branch.py">Branch</a></code>
- <code title="get /v1/branches">client.branches.<a href="./src/knock_mapi/resources/branches.py">list</a>(\*\*<a href="src/knock_mapi/types/branch_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/branch.py">SyncEntriesCursor[Branch]</a></code>
- <code title="delete /v1/branches/{branch_slug}">client.branches.<a href="./src/knock_mapi/resources/branches.py">delete</a>(branch_slug, \*\*<a href="src/knock_mapi/types/branch_delete_params.py">params</a>) -> None</code>
- <code title="put /v1/branches/{branch_slug}/rebase">client.branches.<a href="./src/knock_mapi/resources/branches.py">rebase</a>(branch_slug, \*\*<a href="src/knock_mapi/types/branch_rebase_params.py">params</a>) -> <a href="./src/knock_mapi/types/branch.py">Branch</a></code>

# Broadcasts

Types:

```python
from knock_mapi.types import (
    AnalyticsMessageCounts,
    AnalyticsMessageEngagement,
    Broadcast,
    BroadcastRequest,
    WorkflowWaitForEventStep,
    BroadcastDeleteResponse,
    BroadcastAnalyticsResponse,
    BroadcastCancelResponse,
    BroadcastRunResponse,
    BroadcastSendResponse,
    BroadcastUnarchiveResponse,
    BroadcastUpsertResponse,
    BroadcastValidateResponse,
)
```

Methods:

- <code title="get /v1/broadcasts/{broadcast_key}">client.broadcasts.<a href="./src/knock_mapi/resources/broadcasts.py">retrieve</a>(broadcast_key, \*\*<a href="src/knock_mapi/types/broadcast_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/broadcast.py">Broadcast</a></code>
- <code title="get /v1/broadcasts">client.broadcasts.<a href="./src/knock_mapi/resources/broadcasts.py">list</a>(\*\*<a href="src/knock_mapi/types/broadcast_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/broadcast.py">SyncEntriesCursor[Broadcast]</a></code>
- <code title="delete /v1/broadcasts/{broadcast_key}">client.broadcasts.<a href="./src/knock_mapi/resources/broadcasts.py">delete</a>(broadcast_key, \*\*<a href="src/knock_mapi/types/broadcast_delete_params.py">params</a>) -> <a href="./src/knock_mapi/types/broadcast_delete_response.py">BroadcastDeleteResponse</a></code>
- <code title="get /v1/broadcasts/{broadcast_key}/analytics">client.broadcasts.<a href="./src/knock_mapi/resources/broadcasts.py">analytics</a>(broadcast_key, \*\*<a href="src/knock_mapi/types/broadcast_analytics_params.py">params</a>) -> <a href="./src/knock_mapi/types/broadcast_analytics_response.py">BroadcastAnalyticsResponse</a></code>
- <code title="put /v1/broadcasts/{broadcast_key}/cancel">client.broadcasts.<a href="./src/knock_mapi/resources/broadcasts.py">cancel</a>(broadcast_key, \*\*<a href="src/knock_mapi/types/broadcast_cancel_params.py">params</a>) -> <a href="./src/knock_mapi/types/broadcast_cancel_response.py">BroadcastCancelResponse</a></code>
- <code title="put /v1/broadcasts/{broadcast_key}/run">client.broadcasts.<a href="./src/knock_mapi/resources/broadcasts.py">run</a>(broadcast_key, \*\*<a href="src/knock_mapi/types/broadcast_run_params.py">params</a>) -> <a href="./src/knock_mapi/types/broadcast_run_response.py">BroadcastRunResponse</a></code>
- <code title="put /v1/broadcasts/{broadcast_key}/send">client.broadcasts.<a href="./src/knock_mapi/resources/broadcasts.py">send</a>(broadcast_key, \*\*<a href="src/knock_mapi/types/broadcast_send_params.py">params</a>) -> <a href="./src/knock_mapi/types/broadcast_send_response.py">BroadcastSendResponse</a></code>
- <code title="put /v1/broadcasts/{broadcast_key}/unarchive">client.broadcasts.<a href="./src/knock_mapi/resources/broadcasts.py">unarchive</a>(broadcast_key, \*\*<a href="src/knock_mapi/types/broadcast_unarchive_params.py">params</a>) -> <a href="./src/knock_mapi/types/broadcast_unarchive_response.py">BroadcastUnarchiveResponse</a></code>
- <code title="put /v1/broadcasts/{broadcast_key}">client.broadcasts.<a href="./src/knock_mapi/resources/broadcasts.py">upsert</a>(broadcast_key, \*\*<a href="src/knock_mapi/types/broadcast_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/broadcast_upsert_response.py">BroadcastUpsertResponse</a></code>
- <code title="put /v1/broadcasts/{broadcast_key}/validate">client.broadcasts.<a href="./src/knock_mapi/resources/broadcasts.py">validate</a>(broadcast_key, \*\*<a href="src/knock_mapi/types/broadcast_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/broadcast_validate_response.py">BroadcastValidateResponse</a></code>

# Audiences

Types:

```python
from knock_mapi.types import (
    Audience,
    AudienceCondition,
    AudienceRequest,
    DynamicAudience,
    StaticAudience,
    AudienceArchiveResponse,
    AudienceDiscardResponse,
    AudienceUnarchiveResponse,
    AudienceUpsertResponse,
    AudienceValidateResponse,
)
```

Methods:

- <code title="get /v1/audiences/{audience_key}">client.audiences.<a href="./src/knock_mapi/resources/audiences.py">retrieve</a>(audience_key, \*\*<a href="src/knock_mapi/types/audience_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/audience.py">Audience</a></code>
- <code title="get /v1/audiences">client.audiences.<a href="./src/knock_mapi/resources/audiences.py">list</a>(\*\*<a href="src/knock_mapi/types/audience_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/audience.py">SyncEntriesCursor[Audience]</a></code>
- <code title="delete /v1/audiences/{audience_key}">client.audiences.<a href="./src/knock_mapi/resources/audiences.py">archive</a>(audience_key, \*\*<a href="src/knock_mapi/types/audience_archive_params.py">params</a>) -> <a href="./src/knock_mapi/types/audience_archive_response.py">AudienceArchiveResponse</a></code>
- <code title="put /v1/audiences/{audience_key}/discard">client.audiences.<a href="./src/knock_mapi/resources/audiences.py">discard</a>(audience_key, \*\*<a href="src/knock_mapi/types/audience_discard_params.py">params</a>) -> <a href="./src/knock_mapi/types/audience_discard_response.py">AudienceDiscardResponse</a></code>
- <code title="put /v1/audiences/{audience_key}/unarchive">client.audiences.<a href="./src/knock_mapi/resources/audiences.py">unarchive</a>(audience_key, \*\*<a href="src/knock_mapi/types/audience_unarchive_params.py">params</a>) -> <a href="./src/knock_mapi/types/audience_unarchive_response.py">AudienceUnarchiveResponse</a></code>
- <code title="put /v1/audiences/{audience_key}">client.audiences.<a href="./src/knock_mapi/resources/audiences.py">upsert</a>(audience_key, \*\*<a href="src/knock_mapi/types/audience_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/audience_upsert_response.py">AudienceUpsertResponse</a></code>
- <code title="put /v1/audiences/{audience_key}/validate">client.audiences.<a href="./src/knock_mapi/resources/audiences.py">validate</a>(audience_key, \*\*<a href="src/knock_mapi/types/audience_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/audience_validate_response.py">AudienceValidateResponse</a></code>

# Goals

Types:

```python
from knock_mapi.types import (
    Goal,
    GoalCondition,
    GoalRequest,
    WorkflowWaitForEventAudienceEvent,
    WorkflowWaitForEventIntegrationSourceEvent,
    GoalArchiveResponse,
    GoalCloneResponse,
    GoalUpsertResponse,
    GoalValidateResponse,
)
```

Methods:

- <code title="get /v1/goals/{goal_key}">client.goals.<a href="./src/knock_mapi/resources/goals/goals.py">retrieve</a>(goal_key, \*\*<a href="src/knock_mapi/types/goal_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/goal.py">Goal</a></code>
- <code title="get /v1/goals">client.goals.<a href="./src/knock_mapi/resources/goals/goals.py">list</a>(\*\*<a href="src/knock_mapi/types/goal_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/goal.py">SyncEntriesCursor[Goal]</a></code>
- <code title="delete /v1/goals/{goal_key}">client.goals.<a href="./src/knock_mapi/resources/goals/goals.py">archive</a>(goal_key, \*\*<a href="src/knock_mapi/types/goal_archive_params.py">params</a>) -> <a href="./src/knock_mapi/types/goal_archive_response.py">GoalArchiveResponse</a></code>
- <code title="post /v1/goals/{goal_key}/clone">client.goals.<a href="./src/knock_mapi/resources/goals/goals.py">clone</a>(goal_key, \*\*<a href="src/knock_mapi/types/goal_clone_params.py">params</a>) -> <a href="./src/knock_mapi/types/goal_clone_response.py">GoalCloneResponse</a></code>
- <code title="put /v1/goals/{goal_key}">client.goals.<a href="./src/knock_mapi/resources/goals/goals.py">upsert</a>(goal_key, \*\*<a href="src/knock_mapi/types/goal_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/goal_upsert_response.py">GoalUpsertResponse</a></code>
- <code title="put /v1/goals/{goal_key}/validate">client.goals.<a href="./src/knock_mapi/resources/goals/goals.py">validate</a>(goal_key, \*\*<a href="src/knock_mapi/types/goal_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/goal_validate_response.py">GoalValidateResponse</a></code>

## Attachments

Types:

```python
from knock_mapi.types.goals import (
    GoalResourceAttachment,
    AttachmentUpdateResponse,
    AttachmentListResponse,
    AttachmentDeleteResponse,
)
```

Methods:

- <code title="put /v1/goals/{goal_key}/attachments/{resource_type}/{resource_key}">client.goals.attachments.<a href="./src/knock_mapi/resources/goals/attachments.py">update</a>(resource_key, \*, goal_key, resource_type, \*\*<a href="src/knock_mapi/types/goals/attachment_update_params.py">params</a>) -> <a href="./src/knock_mapi/types/goals/attachment_update_response.py">AttachmentUpdateResponse</a></code>
- <code title="get /v1/goals/{goal_key}/attachments">client.goals.attachments.<a href="./src/knock_mapi/resources/goals/attachments.py">list</a>(goal_key, \*\*<a href="src/knock_mapi/types/goals/attachment_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/goals/attachment_list_response.py">AttachmentListResponse</a></code>
- <code title="delete /v1/goals/{goal_key}/attachments/{resource_type}/{resource_key}">client.goals.attachments.<a href="./src/knock_mapi/resources/goals/attachments.py">delete</a>(resource_key, \*, goal_key, resource_type, \*\*<a href="src/knock_mapi/types/goals/attachment_delete_params.py">params</a>) -> <a href="./src/knock_mapi/types/goals/attachment_delete_response.py">AttachmentDeleteResponse</a></code>

# Assets

Types:

```python
from knock_mapi.types import Asset, AssetDeleteResponse, AssetUploadsResponse
```

Methods:

- <code title="post /v1/assets">client.assets.<a href="./src/knock_mapi/resources/assets.py">create</a>(\*\*<a href="src/knock_mapi/types/asset_create_params.py">params</a>) -> <a href="./src/knock_mapi/types/asset.py">Asset</a></code>
- <code title="get /v1/assets">client.assets.<a href="./src/knock_mapi/resources/assets.py">list</a>(\*\*<a href="src/knock_mapi/types/asset_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/asset.py">SyncEntriesCursor[Asset]</a></code>
- <code title="delete /v1/assets/{asset_id}">client.assets.<a href="./src/knock_mapi/resources/assets.py">delete</a>(asset_id) -> <a href="./src/knock_mapi/types/asset_delete_response.py">AssetDeleteResponse</a></code>
- <code title="post /v1/assets/uploads">client.assets.<a href="./src/knock_mapi/resources/assets.py">uploads</a>(\*\*<a href="src/knock_mapi/types/asset_uploads_params.py">params</a>) -> <a href="./src/knock_mapi/types/asset_uploads_response.py">AssetUploadsResponse</a></code>

# Tags

Types:

```python
from knock_mapi.types import Tag, TagListResponse, TagUpsertResponse
```

Methods:

- <code title="get /v1/tags">client.tags.<a href="./src/knock_mapi/resources/tags.py">list</a>() -> <a href="./src/knock_mapi/types/tag_list_response.py">TagListResponse</a></code>
- <code title="delete /v1/tags/{name}">client.tags.<a href="./src/knock_mapi/resources/tags.py">delete</a>(name) -> None</code>
- <code title="put /v1/tags/{name}">client.tags.<a href="./src/knock_mapi/resources/tags.py">upsert</a>(name, \*\*<a href="src/knock_mapi/types/tag_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/tag_upsert_response.py">TagUpsertResponse</a></code>

# Schemas

Types:

```python
from knock_mapi.types import (
    ItemSchema,
    ItemSchemaProperty,
    ItemSchemaRequest,
    SchemaRetrieveResponse,
    SchemaListResponse,
    SchemaUpsertResponse,
    SchemaValidateResponse,
)
```

Methods:

- <code title="get /v1/schemas/{item_type}">client.schemas.<a href="./src/knock_mapi/resources/schemas.py">retrieve</a>(item_type, \*\*<a href="src/knock_mapi/types/schema_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/schema_retrieve_response.py">SchemaRetrieveResponse</a></code>
- <code title="get /v1/schemas">client.schemas.<a href="./src/knock_mapi/resources/schemas.py">list</a>(\*\*<a href="src/knock_mapi/types/schema_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/schema_list_response.py">SchemaListResponse</a></code>
- <code title="put /v1/schemas/{item_type}">client.schemas.<a href="./src/knock_mapi/resources/schemas.py">upsert</a>(item_type, \*\*<a href="src/knock_mapi/types/schema_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/schema_upsert_response.py">SchemaUpsertResponse</a></code>
- <code title="put /v1/schemas/{item_type}/validate">client.schemas.<a href="./src/knock_mapi/resources/schemas.py">validate</a>(item_type, \*\*<a href="src/knock_mapi/types/schema_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/schema_validate_response.py">SchemaValidateResponse</a></code>

# PreferenceCenter

Types:

```python
from knock_mapi.types import (
    PreferenceCenterRetrieveResponse,
    PreferenceCenterResetResponse,
    PreferenceCenterUpsertResponse,
)
```

Methods:

- <code title="get /v1/preference_center">client.preference_center.<a href="./src/knock_mapi/resources/preference_center.py">retrieve</a>(\*\*<a href="src/knock_mapi/types/preference_center_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/preference_center_retrieve_response.py">PreferenceCenterRetrieveResponse</a></code>
- <code title="put /v1/preference_center/reset">client.preference_center.<a href="./src/knock_mapi/resources/preference_center.py">reset</a>(\*\*<a href="src/knock_mapi/types/preference_center_reset_params.py">params</a>) -> <a href="./src/knock_mapi/types/preference_center_reset_response.py">PreferenceCenterResetResponse</a></code>
- <code title="put /v1/preference_center">client.preference_center.<a href="./src/knock_mapi/resources/preference_center.py">upsert</a>(\*\*<a href="src/knock_mapi/types/preference_center_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/preference_center_upsert_response.py">PreferenceCenterUpsertResponse</a></code>

# Billing

Types:

```python
from knock_mapi.types import BillingSummary
```

Methods:

- <code title="get /v1/billing/summary">client.billing.<a href="./src/knock_mapi/resources/billing.py">retrieve_summary</a>() -> <a href="./src/knock_mapi/types/billing_summary.py">BillingSummary</a></code>

# PreferenceCategories

Types:

```python
from knock_mapi.types import (
    PreferenceCategory,
    PreferenceCategoryListResponse,
    PreferenceCategoryUpsertResponse,
)
```

Methods:

- <code title="get /v1/preference_categories">client.preference_categories.<a href="./src/knock_mapi/resources/preference_categories.py">list</a>() -> <a href="./src/knock_mapi/types/preference_category_list_response.py">PreferenceCategoryListResponse</a></code>
- <code title="delete /v1/preference_categories/{name}">client.preference_categories.<a href="./src/knock_mapi/resources/preference_categories.py">delete</a>(name) -> None</code>
- <code title="put /v1/preference_categories/{name}">client.preference_categories.<a href="./src/knock_mapi/resources/preference_categories.py">upsert</a>(name) -> <a href="./src/knock_mapi/types/preference_category_upsert_response.py">PreferenceCategoryUpsertResponse</a></code>

# ReusableRequests

Types:

```python
from knock_mapi.types import (
    ReusableRequest,
    ReusableRequestRequest,
    ReusableRequestSettings,
    ReusableRequestArchiveResponse,
    ReusableRequestDiscardResponse,
    ReusableRequestUnarchiveResponse,
    ReusableRequestUpsertResponse,
    ReusableRequestValidateResponse,
)
```

Methods:

- <code title="get /v1/reusable_requests/{reusable_request_key}">client.reusable_requests.<a href="./src/knock_mapi/resources/reusable_requests.py">retrieve</a>(reusable_request_key, \*\*<a href="src/knock_mapi/types/reusable_request_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/reusable_request.py">ReusableRequest</a></code>
- <code title="get /v1/reusable_requests">client.reusable_requests.<a href="./src/knock_mapi/resources/reusable_requests.py">list</a>(\*\*<a href="src/knock_mapi/types/reusable_request_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/reusable_request.py">SyncEntriesCursor[ReusableRequest]</a></code>
- <code title="delete /v1/reusable_requests/{reusable_request_key}">client.reusable_requests.<a href="./src/knock_mapi/resources/reusable_requests.py">archive</a>(reusable_request_key, \*\*<a href="src/knock_mapi/types/reusable_request_archive_params.py">params</a>) -> <a href="./src/knock_mapi/types/reusable_request_archive_response.py">ReusableRequestArchiveResponse</a></code>
- <code title="put /v1/reusable_requests/{reusable_request_key}/discard">client.reusable_requests.<a href="./src/knock_mapi/resources/reusable_requests.py">discard</a>(reusable_request_key, \*\*<a href="src/knock_mapi/types/reusable_request_discard_params.py">params</a>) -> <a href="./src/knock_mapi/types/reusable_request_discard_response.py">ReusableRequestDiscardResponse</a></code>
- <code title="put /v1/reusable_requests/{reusable_request_key}/unarchive">client.reusable_requests.<a href="./src/knock_mapi/resources/reusable_requests.py">unarchive</a>(reusable_request_key, \*\*<a href="src/knock_mapi/types/reusable_request_unarchive_params.py">params</a>) -> <a href="./src/knock_mapi/types/reusable_request_unarchive_response.py">ReusableRequestUnarchiveResponse</a></code>
- <code title="put /v1/reusable_requests/{reusable_request_key}">client.reusable_requests.<a href="./src/knock_mapi/resources/reusable_requests.py">upsert</a>(reusable_request_key, \*\*<a href="src/knock_mapi/types/reusable_request_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/reusable_request_upsert_response.py">ReusableRequestUpsertResponse</a></code>
- <code title="put /v1/reusable_requests/{reusable_request_key}/validate">client.reusable_requests.<a href="./src/knock_mapi/resources/reusable_requests.py">validate</a>(reusable_request_key, \*\*<a href="src/knock_mapi/types/reusable_request_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/reusable_request_validate_response.py">ReusableRequestValidateResponse</a></code>

# AuditLogs

Types:

```python
from knock_mapi.types import AuditLogListResponse
```

Methods:

- <code title="get /v1/audit_logs">client.audit_logs.<a href="./src/knock_mapi/resources/audit_logs.py">list</a>(\*\*<a href="src/knock_mapi/types/audit_log_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/audit_log_list_response.py">SyncEntriesCursor[AuditLogListResponse]</a></code>

# Webhooks

Types:

```python
from knock_mapi.types import (
    Webhook,
    WebhookRequest,
    WebhookCreateResponse,
    WebhookUpdateResponse,
    WebhookDeleteResponse,
)
```

Methods:

- <code title="post /v1/webhooks">client.webhooks.<a href="./src/knock_mapi/resources/webhooks.py">create</a>(\*\*<a href="src/knock_mapi/types/webhook_create_params.py">params</a>) -> <a href="./src/knock_mapi/types/webhook_create_response.py">WebhookCreateResponse</a></code>
- <code title="get /v1/webhooks/{id}">client.webhooks.<a href="./src/knock_mapi/resources/webhooks.py">retrieve</a>(id, \*\*<a href="src/knock_mapi/types/webhook_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/webhook.py">Webhook</a></code>
- <code title="put /v1/webhooks/{id}">client.webhooks.<a href="./src/knock_mapi/resources/webhooks.py">update</a>(id, \*\*<a href="src/knock_mapi/types/webhook_update_params.py">params</a>) -> <a href="./src/knock_mapi/types/webhook_update_response.py">WebhookUpdateResponse</a></code>
- <code title="get /v1/webhooks">client.webhooks.<a href="./src/knock_mapi/resources/webhooks.py">list</a>(\*\*<a href="src/knock_mapi/types/webhook_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/webhook.py">SyncEntriesCursor[Webhook]</a></code>
- <code title="delete /v1/webhooks/{id}">client.webhooks.<a href="./src/knock_mapi/resources/webhooks.py">delete</a>(id, \*\*<a href="src/knock_mapi/types/webhook_delete_params.py">params</a>) -> <a href="./src/knock_mapi/types/webhook_delete_response.py">WebhookDeleteResponse</a></code>

# WarehouseSyncs

Types:

```python
from knock_mapi.types import (
    WarehouseSync,
    WarehouseSyncChangeTracking,
    WarehouseSyncMapping,
    WarehouseSyncRequest,
    WarehouseSyncSource,
    WarehouseSyncTarget,
    WarehouseSyncDeleteResponse,
    WarehouseSyncListRunsResponse,
    WarehouseSyncRetryDeliveryResponse,
    WarehouseSyncRunResponse,
    WarehouseSyncUpdateSettingsResponse,
    WarehouseSyncUpsertResponse,
    WarehouseSyncValidateResponse,
)
```

Methods:

- <code title="get /v1/warehouse_syncs/{warehouse_sync_key}">client.warehouse_syncs.<a href="./src/knock_mapi/resources/warehouse_syncs.py">retrieve</a>(warehouse_sync_key, \*\*<a href="src/knock_mapi/types/warehouse_sync_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_sync.py">WarehouseSync</a></code>
- <code title="get /v1/warehouse_syncs">client.warehouse_syncs.<a href="./src/knock_mapi/resources/warehouse_syncs.py">list</a>(\*\*<a href="src/knock_mapi/types/warehouse_sync_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_sync.py">SyncEntriesCursor[WarehouseSync]</a></code>
- <code title="delete /v1/warehouse_syncs/{warehouse_sync_key}">client.warehouse_syncs.<a href="./src/knock_mapi/resources/warehouse_syncs.py">delete</a>(warehouse_sync_key, \*\*<a href="src/knock_mapi/types/warehouse_sync_delete_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_sync_delete_response.py">WarehouseSyncDeleteResponse</a></code>
- <code title="get /v1/warehouse_syncs/{warehouse_sync_key}/runs">client.warehouse_syncs.<a href="./src/knock_mapi/resources/warehouse_syncs.py">list_runs</a>(warehouse_sync_key, \*\*<a href="src/knock_mapi/types/warehouse_sync_list_runs_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_sync_list_runs_response.py">WarehouseSyncListRunsResponse</a></code>
- <code title="put /v1/warehouse_syncs/{warehouse_sync_key}/retry_delivery">client.warehouse_syncs.<a href="./src/knock_mapi/resources/warehouse_syncs.py">retry_delivery</a>(warehouse_sync_key, \*\*<a href="src/knock_mapi/types/warehouse_sync_retry_delivery_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_sync_retry_delivery_response.py">WarehouseSyncRetryDeliveryResponse</a></code>
- <code title="put /v1/warehouse_syncs/{warehouse_sync_key}/run">client.warehouse_syncs.<a href="./src/knock_mapi/resources/warehouse_syncs.py">run</a>(warehouse_sync_key, \*\*<a href="src/knock_mapi/types/warehouse_sync_run_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_sync_run_response.py">WarehouseSyncRunResponse</a></code>
- <code title="put /v1/warehouse_syncs/{warehouse_sync_key}/settings">client.warehouse_syncs.<a href="./src/knock_mapi/resources/warehouse_syncs.py">update_settings</a>(warehouse_sync_key, \*\*<a href="src/knock_mapi/types/warehouse_sync_update_settings_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_sync_update_settings_response.py">WarehouseSyncUpdateSettingsResponse</a></code>
- <code title="put /v1/warehouse_syncs/{warehouse_sync_key}">client.warehouse_syncs.<a href="./src/knock_mapi/resources/warehouse_syncs.py">upsert</a>(warehouse_sync_key, \*\*<a href="src/knock_mapi/types/warehouse_sync_upsert_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_sync_upsert_response.py">WarehouseSyncUpsertResponse</a></code>
- <code title="put /v1/warehouse_syncs/{warehouse_sync_key}/validate">client.warehouse_syncs.<a href="./src/knock_mapi/resources/warehouse_syncs.py">validate</a>(warehouse_sync_key, \*\*<a href="src/knock_mapi/types/warehouse_sync_validate_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_sync_validate_response.py">WarehouseSyncValidateResponse</a></code>

# HeadlessAccounts

Types:

```python
from knock_mapi.types import (
    HeadlessAccountCreateResponse,
    HeadlessAccountChallengeResponse,
    HeadlessAccountClaimResponse,
    HeadlessAccountRetrieveStatusResponse,
)
```

Methods:

- <code title="post /v1/headless_accounts">client.headless_accounts.<a href="./src/knock_mapi/resources/headless_accounts.py">create</a>(\*\*<a href="src/knock_mapi/types/headless_account_create_params.py">params</a>) -> <a href="./src/knock_mapi/types/headless_account_create_response.py">HeadlessAccountCreateResponse</a></code>
- <code title="post /v1/headless_accounts/challenge">client.headless_accounts.<a href="./src/knock_mapi/resources/headless_accounts.py">challenge</a>() -> <a href="./src/knock_mapi/types/headless_account_challenge_response.py">HeadlessAccountChallengeResponse</a></code>
- <code title="post /v1/headless_accounts/claim">client.headless_accounts.<a href="./src/knock_mapi/resources/headless_accounts.py">claim</a>(\*\*<a href="src/knock_mapi/types/headless_account_claim_params.py">params</a>) -> <a href="./src/knock_mapi/types/headless_account_claim_response.py">HeadlessAccountClaimResponse</a></code>
- <code title="get /v1/headless_accounts/status">client.headless_accounts.<a href="./src/knock_mapi/resources/headless_accounts.py">retrieve_status</a>() -> <a href="./src/knock_mapi/types/headless_account_retrieve_status_response.py">HeadlessAccountRetrieveStatusResponse</a></code>

# Warehouses

Types:

```python
from knock_mapi.types import (
    Warehouse,
    WarehouseUpdateResponse,
    WarehouseDeleteResponse,
    WarehouseTestResponse,
)
```

Methods:

- <code title="get /v1/warehouses/{warehouse_key}">client.warehouses.<a href="./src/knock_mapi/resources/warehouses.py">retrieve</a>(warehouse_key, \*\*<a href="src/knock_mapi/types/warehouse_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse.py">Warehouse</a></code>
- <code title="put /v1/warehouses/{warehouse_key}">client.warehouses.<a href="./src/knock_mapi/resources/warehouses.py">update</a>(warehouse_key, \*\*<a href="src/knock_mapi/types/warehouse_update_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_update_response.py">WarehouseUpdateResponse</a></code>
- <code title="get /v1/warehouses">client.warehouses.<a href="./src/knock_mapi/resources/warehouses.py">list</a>(\*\*<a href="src/knock_mapi/types/warehouse_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse.py">SyncEntriesCursor[Warehouse]</a></code>
- <code title="delete /v1/warehouses/{warehouse_key}">client.warehouses.<a href="./src/knock_mapi/resources/warehouses.py">delete</a>(warehouse_key, \*\*<a href="src/knock_mapi/types/warehouse_delete_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_delete_response.py">WarehouseDeleteResponse</a></code>
- <code title="put /v1/warehouses/{warehouse_key}/test">client.warehouses.<a href="./src/knock_mapi/resources/warehouses.py">test</a>(warehouse_key, \*\*<a href="src/knock_mapi/types/warehouse_test_params.py">params</a>) -> <a href="./src/knock_mapi/types/warehouse_test_response.py">WarehouseTestResponse</a></code>

# Feedback

Types:

```python
from knock_mapi.types import FeedbackCreateResponse
```

Methods:

- <code title="post /v1/feedback">client.feedback.<a href="./src/knock_mapi/resources/feedback.py">create</a>(\*\*<a href="src/knock_mapi/types/feedback_create_params.py">params</a>) -> <a href="./src/knock_mapi/types/feedback_create_response.py">FeedbackCreateResponse</a></code>

# ChannelProviders

Types:

```python
from knock_mapi.types import ChannelProvider, ChannelProviderListResponse
```

Methods:

- <code title="get /v1/channel_providers/{provider_id}">client.channel_providers.<a href="./src/knock_mapi/resources/channel_providers.py">retrieve</a>(provider_id) -> <a href="./src/knock_mapi/types/channel_provider.py">ChannelProvider</a></code>
- <code title="get /v1/channel_providers">client.channel_providers.<a href="./src/knock_mapi/resources/channel_providers.py">list</a>() -> <a href="./src/knock_mapi/types/channel_provider_list_response.py">ChannelProviderListResponse</a></code>

# GuideGroups

Types:

```python
from knock_mapi.types import (
    GuideGroup,
    GuideGroupDisplayInterval,
    GuideGroupDisplaySequence,
    GuideGroupUpdateResponse,
    GuideGroupListResponse,
)
```

Methods:

- <code title="get /v1/guide_groups/{guide_group_key}">client.guide_groups.<a href="./src/knock_mapi/resources/guide_groups.py">retrieve</a>(guide_group_key, \*\*<a href="src/knock_mapi/types/guide_group_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide_group.py">GuideGroup</a></code>
- <code title="put /v1/guide_groups/{guide_group_key}">client.guide_groups.<a href="./src/knock_mapi/resources/guide_groups.py">update</a>(guide_group_key, \*\*<a href="src/knock_mapi/types/guide_group_update_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide_group_update_response.py">GuideGroupUpdateResponse</a></code>
- <code title="get /v1/guide_groups">client.guide_groups.<a href="./src/knock_mapi/resources/guide_groups.py">list</a>(\*\*<a href="src/knock_mapi/types/guide_group_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/guide_group_list_response.py">GuideGroupListResponse</a></code>

# Domains

Types:

```python
from knock_mapi.types import Domain, DomainUpdateResponse, DomainVerifyResponse
```

Methods:

- <code title="get /v1/domains/{hostname}">client.domains.<a href="./src/knock_mapi/resources/domains.py">retrieve</a>(hostname) -> <a href="./src/knock_mapi/types/domain.py">Domain</a></code>
- <code title="put /v1/domains/{hostname}">client.domains.<a href="./src/knock_mapi/resources/domains.py">update</a>(hostname, \*\*<a href="src/knock_mapi/types/domain_update_params.py">params</a>) -> <a href="./src/knock_mapi/types/domain_update_response.py">DomainUpdateResponse</a></code>
- <code title="get /v1/domains">client.domains.<a href="./src/knock_mapi/resources/domains.py">list</a>(\*\*<a href="src/knock_mapi/types/domain_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/domain.py">SyncEntriesCursor[Domain]</a></code>
- <code title="delete /v1/domains/{hostname}">client.domains.<a href="./src/knock_mapi/resources/domains.py">delete</a>(hostname) -> None</code>
- <code title="put /v1/domains/{hostname}/verify">client.domains.<a href="./src/knock_mapi/resources/domains.py">verify</a>(hostname) -> <a href="./src/knock_mapi/types/domain_verify_response.py">DomainVerifyResponse</a></code>

# SigningKeys

Types:

```python
from knock_mapi.types import SigningKey
```

Methods:

- <code title="post /v1/signing_keys">client.signing_keys.<a href="./src/knock_mapi/resources/signing_keys.py">create</a>(\*\*<a href="src/knock_mapi/types/signing_key_create_params.py">params</a>) -> <a href="./src/knock_mapi/types/signing_key.py">SigningKey</a></code>
- <code title="get /v1/signing_keys">client.signing_keys.<a href="./src/knock_mapi/resources/signing_keys.py">list</a>(\*\*<a href="src/knock_mapi/types/signing_key_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/signing_key.py">SyncEntriesCursor[SigningKey]</a></code>

# Analytics

Types:

```python
from knock_mapi.types import MessageAnalyticsBreakdown, AnalyticsMessagesResponse
```

Methods:

- <code title="get /v1/analytics/messages">client.analytics.<a href="./src/knock_mapi/resources/analytics.py">messages</a>(\*\*<a href="src/knock_mapi/types/analytics_messages_params.py">params</a>) -> <a href="./src/knock_mapi/types/analytics_messages_response.py">AnalyticsMessagesResponse</a></code>

# APILogs

Types:

```python
from knock_mapi.types import APILog
```

Methods:

- <code title="get /v1/api_logs/{request_id}">client.api_logs.<a href="./src/knock_mapi/resources/api_logs.py">retrieve</a>(request_id, \*\*<a href="src/knock_mapi/types/api_log_retrieve_params.py">params</a>) -> <a href="./src/knock_mapi/types/api_log.py">APILog</a></code>
- <code title="get /v1/api_logs">client.api_logs.<a href="./src/knock_mapi/resources/api_logs.py">list</a>(\*\*<a href="src/knock_mapi/types/api_log_list_params.py">params</a>) -> <a href="./src/knock_mapi/types/api_log.py">SyncEntriesCursor[APILog]</a></code>
