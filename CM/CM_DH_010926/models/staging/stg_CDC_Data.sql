{{ config(materialized='view') }}

select
    FIGURE,
    SETTING,
    INDICATOR,
    GROUP,
    SUBGROUP,
    TIME,
    START_TIME,
    END_TIME,
    VALUE,
    MEASURE
from {{ source('CDC_Data', 'candidate_DavidHelmken_mental_health') }}