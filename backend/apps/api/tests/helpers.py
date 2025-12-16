def execute_query(client, query, variables=None):
    result = client.execute(query, variables=variables)
    if result.get("errors"):
        raise Exception(f"GraphQL errors: {result['errors']}")
    return result


def execute_mutation(client, mutation, variables=None):
    return execute_query(client, mutation, variables)


def assert_no_errors(result):
    assert "errors" not in result or not result["errors"]


def assert_success(result, mutation_name):
    assert result["data"][mutation_name]["success"] is True
    assert not result["data"][mutation_name]["errors"]
