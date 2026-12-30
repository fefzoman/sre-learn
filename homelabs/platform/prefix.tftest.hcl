run "source_scope" {
  command = plan
  assert {
    condition     = output.contract.key_prefix == "reports/v1/inventory/"
    error_message = "Expected a source-specific prefix."
  }
}
run "reject_wildcard" {
  command = plan
  variables {
    source_name = "*"
  }
  expect_failures = [var.source_name]
}

run "candidate_scope" {
  command = plan
  variables {
    layout = "v2"
  }
  assert {
    condition = (
      output.contract.key_prefix == "reports/v2/inventory/" &&
      output.contract.read_action == "s3:GetObject" &&
      output.contract.principal == "inventory-reader" &&
      output.contract.decrypt_key == "inventory-key"
    )
    error_message = "Candidate must retain the narrow reader contract."
  }
}
