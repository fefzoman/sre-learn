run "source_scope" {
  command = plan
  assert {
    condition     = output.contract.key_prefix == "landing/orders/"
    error_message = "Expected a source-specific prefix."
  }
}
run "reject_wildcard" {
  command = plan
  variables {
    source = "*"
  }
  expect_failures = [var.source]
}
