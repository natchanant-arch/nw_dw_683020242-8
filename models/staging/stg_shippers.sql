select
    id          as shipper_id,
    company     as shipper_company,
    address,
    city,
    state_province,
    zip_postal_code,
    country_region
from {{ source('raw', 'shippers') }}