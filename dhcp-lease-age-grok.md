# DHCP Lease Age Grok Pattern

## Log Example
```
Mar 10 10:03:47 lurch dhcpd[2976491]: reuse_lease: lease age 5510 (secs) under 25% threshold, reply with unaltered, existing lease for 129.22.157.67
```

## Grok Pattern (Lease Age Only)

```
.*lease age %{NUMBER:lease_age} \(secs\).*
```

This pattern will extract only the `lease_age` field: `5510`

## Extracted Field

- `lease_age`: `5510` (as integer/number)

## Usage Examples

### Logstash Configuration
```ruby
filter {
  grok {
    match => { "message" => ".*lease age %{NUMBER:lease_age} \(secs\).*" }
  }
  
  # Convert lease_age to integer
  mutate {
    convert => { "lease_age" => "integer" }
  }
}
```

### Elasticsearch Ingest Pipeline
```json
{
  "description": "Extract DHCP lease age",
  "processors": [
    {
      "grok": {
        "field": "message",
        "patterns": [
          ".*lease age %{NUMBER:lease_age} \\(secs\\).*"
        ]
      }
    },
    {
      "convert": {
        "field": "lease_age",
        "type": "integer"
      }
    }
  ]
}
```

## Testing

You can test this pattern using:
- [Grok Debugger](https://grokdebug.herokuapp.com/)
- Logstash with `--configtest`
- Elasticsearch Grok processor test API

## Notes

- The pattern uses `.*` at the beginning and end to match any text before/after the lease age
- `\(` and `\)` match literal parentheses around "(secs)"
- `%{NUMBER}` captures the numeric lease age value
- The pattern is flexible and will work even if the log format changes slightly (as long as "lease age" and "(secs)" are present)
