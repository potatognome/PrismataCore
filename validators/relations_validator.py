def validate_relations(cmf: dict, known_udis: set[str]) -> None:
    rel = cmf["relations"]

    for field in ("depends_on", "provides", "conflicts_with"):
        if field not in rel:
            raise ValueError(f"relations.{field} missing")
        value = rel[field]
        if isinstance(value, list):
            udis = value
        elif isinstance(value, dict) and set(value) == {"udi-ref-set"}:
            udis = value["udi-ref-set"]
            if not isinstance(udis, list):
                raise ValueError(f"relations.{field}.udi-ref-set must be a list")
        else:
            raise ValueError(
                f"relations.{field} must be a list or object containing udi-ref-set"
            )

        for udi in udis:
            if not isinstance(udi, str):
                raise ValueError(f"relations.{field} entry must be a string UDI")
            if udi not in known_udis:
                # you can choose: warn vs error; here we error
                raise ValueError(f"relations.{field} references unknown UDI '{udi}'")
