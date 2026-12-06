import json
import os
from pprint import pprint

import pytest

from fhircraft.fhir.mapper.lexer import FHIRMappingLanguageLexer
from fhircraft.fhir.mapper.parser import FHIRMappingLanguageParser
from fhircraft.fhir.resources.datatypes.R5.core.structure_map import *
from fhircraft.fhir.resources.datatypes.R4B.core.structure_map import (
    StructureMap as R4B_StructureMap,
)


@pytest.fixture(scope="module")
def map_init():
    return "map 'http://example.org' = 'ExampleMap'"


def construct_structure_map(**kwargs):
    return StructureMap.model_construct(
        name="ExampleMap", url="http://example.org", **kwargs
    )


def add_rules_to_basic_map(rules, documentation=None):
    return construct_structure_map(
        group=[
            StructureMapGroup(
                documentation=documentation,
                name="mapExample",
                input=[
                    StructureMapGroupInput(name="src", mode="source"),
                    StructureMapGroupInput(name="tgt", mode="target"),
                ],
                rule=rules,
            )
        ],
    )


@pytest.fixture(scope="module")
def parser():
    return FHIRMappingLanguageParser(
        fhir_release="R5", lexer_class=FHIRMappingLanguageLexer
    )


@pytest.fixture(scope="module")
def r4b_parser():
    return FHIRMappingLanguageParser(
        fhir_release="R4B", lexer_class=FHIRMappingLanguageLexer
    )


# Format: (string, expected_object)
parser_test_cases = (
    # ----------------- METADATA DECLARATION  -----------------
    (
        """
        /// id = 'example-meta'
        """,
        construct_structure_map(id="example-meta"),
    ),
    (
        """/// title = 'Example map'""",
        construct_structure_map(title="Example map"),
    ),
    (
        """/// description = 'A test map'""",
        construct_structure_map(description="A test map"),
    ),
    # ----------------- STRUCTURE DECLARATION  -----------------
    (
        """uses 'http://example.org' as source""",
        construct_structure_map(
            structure=[StructureMapStructure(url="http://example.org", mode="source")]
        ),
    ),
    (
        """uses 'http://example.org' alias example as source""",
        construct_structure_map(
            structure=[
                StructureMapStructure(
                    url="http://example.org", mode="source", alias="example"
                )
            ]
        ),
    ),
    (
        """
        // Just a comment 
        uses 'http://example.org' as source
        """,
        construct_structure_map(
            structure=[
                StructureMapStructure(
                    url="http://example.org",
                    mode="source",
                )
            ]
        ),
    ),
    (
        """
        uses 'http://example.org' as target
        uses 'http://example.org' as queried
        uses 'http://example.org' as produced
        """,
        construct_structure_map(
            structure=[
                StructureMapStructure(url="http://example.org", mode="target"),
                StructureMapStructure(url="http://example.org", mode="queried"),
                StructureMapStructure(url="http://example.org", mode="produced"),
            ]
        ),
    ),
    (
        """uses 'http://example.org' as source
        uses 'http://another.org' alias another as target""",
        construct_structure_map(
            structure=[
                StructureMapStructure(url="http://example.org", mode="source"),
                StructureMapStructure(
                    url="http://another.org", mode="target", alias="another"
                ),
            ]
        ),
    ),
    # ----------------- IMPORTS DECLARATION  -----------------
    (
        """imports 'http://example.org'""",
        construct_structure_map(import_=["http://example.org"]),
    ),
    (
        """
        // Just a comment
        imports 'http://example1.org' \n imports 'http://example2.org'""",
        construct_structure_map(import_=["http://example1.org", "http://example2.org"]),
    ),
    (
        """
        imports 'http://example.org'
        imports 'http://another.org'
        imports 'http://third.org'""",
        construct_structure_map(
            import_=["http://example.org", "http://another.org", "http://third.org"]
        ),
    ),
    # ----------------- CONSTANT DECLARATION  -----------------
    (
        """let myConst = 12;""",
        construct_structure_map(const=[StructureMapConst(name="myConst", value="12")]),
    ),
    (
        """let myConst = 'string';""",
        construct_structure_map(
            const=[StructureMapConst(name="myConst", value="'string'")]
        ),
    ),
    (
        """let myConst = 'urn:oid:2.16.756.5.32';""",
        construct_structure_map(
            const=[StructureMapConst(name="myConst", value="'urn:oid:2.16.756.5.32'")]
        ),
    ),
    (
        """let myConst = a.b.substring(1, 2);""",
        construct_structure_map(
            const=[StructureMapConst(name="myConst", value="a.b.substring(1, 2)")]
        ),
    ),
    (
        """let myConst1 = 1; \n let myConst2 = 2;""",
        construct_structure_map(
            const=[
                StructureMapConst(name="myConst1", value="1"),
                StructureMapConst(name="myConst2", value="2"),
            ]
        ),
    ),
    (
        """
        let const1 = 42;
        let const2 = 'foo';
        let const3 = true;
        """,
        construct_structure_map(
            const=[
                StructureMapConst(name="const1", value="42"),
                StructureMapConst(name="const2", value="'foo'"),
                StructureMapConst(name="const3", value="true"),
            ]
        ),
    ),
    # ----------------- GROUPS DECLARATION  -----------------
    (
        """group mapExample(source src, target tgt){}""",
        construct_structure_map(
            group=[
                StructureMapGroup(
                    name="mapExample",
                    input=[
                        StructureMapGroupInput(name="src", mode="source"),
                        StructureMapGroupInput(name="tgt", mode="target"),
                    ],
                    rule=None,
                )
            ]
        ),
    ),
    (
        """group mapExample(source src: typeA, target tgt: typeB){}""",
        construct_structure_map(
            group=[
                StructureMapGroup(
                    name="mapExample",
                    input=[
                        StructureMapGroupInput(name="src", mode="source", type="typeA"),
                        StructureMapGroupInput(name="tgt", mode="target", type="typeB"),
                    ],
                    rule=None,
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt) extends mapBase {}""",
        construct_structure_map(
            group=[
                StructureMapGroup(
                    name="mapExample",
                    input=[
                        StructureMapGroupInput(name="src", mode="source"),
                        StructureMapGroupInput(name="tgt", mode="target"),
                    ],
                    rule=None,
                    extends="mapBase",
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt) <<type+>> {}""",
        construct_structure_map(
            group=[
                StructureMapGroup(
                    name="mapExample",
                    input=[
                        StructureMapGroupInput(name="src", mode="source"),
                        StructureMapGroupInput(name="tgt", mode="target"),
                    ],
                    rule=None,
                    typeMode="type-and-types",
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt) extends mapBase <<type+>> {}""",
        construct_structure_map(
            group=[
                StructureMapGroup(
                    name="mapExample",
                    input=[
                        StructureMapGroupInput(name="src", mode="source"),
                        StructureMapGroupInput(name="tgt", mode="target"),
                    ],
                    rule=None,
                    extends="mapBase",
                    typeMode="type-and-types",
                )
            ]
        ),
    ),
    # ----------------- RULES DECLARATION  -----------------
    (
        """group mapExample(source src, target tgt){src.fieldA -> tgt.fieldB;}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            variable="-fieldA-",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="fieldB",
                            variable="-fieldB-",
                        )
                    ],
                    dependent=[
                        StructureMapGroupRuleDependent(
                            name="-DefaultMappingGroup-",
                            parameter=[
                                StructureMapGroupRuleDependentParameter(
                                    valueId="-fieldA-"
                                ),
                                StructureMapGroupRuleDependentParameter(
                                    valueId="-fieldB-"
                                ),
                            ],
                        )
                    ],
                    name=None,
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src -> tgt: fieldA, fieldB;}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            variable="-fieldA-",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="fieldA",
                            variable="-fieldA-target-",
                        )
                    ],
                    dependent=[
                        StructureMapGroupRuleDependent(
                            name="-DefaultMappingGroup-",
                            parameter=[
                                StructureMapGroupRuleDependentParameter(
                                    valueId="-fieldA-"
                                ),
                                StructureMapGroupRuleDependentParameter(
                                    valueId="-fieldA-target-"
                                ),
                            ],
                        )
                    ],
                    name=None,
                ),
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldB",
                            variable="-fieldB-",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="fieldB",
                            variable="-fieldB-target-",
                        )
                    ],
                    dependent=[
                        StructureMapGroupRuleDependent(
                            name="-DefaultMappingGroup-",
                            parameter=[
                                StructureMapGroupRuleDependentParameter(
                                    valueId="-fieldB-"
                                ),
                                StructureMapGroupRuleDependentParameter(
                                    valueId="-fieldB-target-"
                                ),
                            ],
                        )
                    ],
                    name=None,
                ),
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.fieldA -> tgt.fieldB 'exampleRule';}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    name="exampleRule",
                    source=[
                        StructureMapGroupRuleSource(
                            context="src", element="fieldA", variable="-fieldA-"
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt", element="fieldB", variable="-fieldB-"
                        )
                    ],
                    dependent=[
                        StructureMapGroupRuleDependent(
                            name="-DefaultMappingGroup-",
                            parameter=[
                                StructureMapGroupRuleDependentParameter(
                                    valueId="-fieldA-"
                                ),
                                StructureMapGroupRuleDependentParameter(
                                    valueId="-fieldB-"
                                ),
                            ],
                        )
                    ],
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.fieldA as a -> tgt.fieldB as b;}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            variable="a",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="fieldB",
                            variable="b",
                        )
                    ],
                    name=None,
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.fieldA as a -> tgt.fieldB = a; src.fieldB as b -> tgt.fieldA = b;}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            variable="a",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="fieldB",
                            transform="copy",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(valueId="a")
                            ],
                        )
                    ],
                ),
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldB",
                            variable="b",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="fieldA",
                            transform="copy",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(valueId="b")
                            ],
                        )
                    ],
                ),
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.fieldA as a 0..* default(fhirpath.expr) where(fhirpath.expr) check(fhirpath.expr);}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            min=0,
                            max="*",
                            variable="a",
                            defaultValue="fhirpath.expr",
                            condition="fhirpath.expr",
                            check="fhirpath.expr",
                        )
                    ],
                    dependent=None,
                    name=None,
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.fieldA as a -> create('Resource') as a;}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            variable="a",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            variable="a",
                            transform="create",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(
                                    valueString="Resource"
                                )
                            ],
                        )
                    ],
                    dependent=None,
                    name=None,
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.fieldA as a -> tgt.fieldB = append('string');}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            variable="a",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="fieldB",
                            transform="append",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(
                                    valueString="string"
                                )
                            ],
                        )
                    ],
                    dependent=None,
                    name=None,
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.fieldA as a then { a.subfieldA as aa -> tgt.fieldA = aa;};}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            variable="a",
                        )
                    ],
                    rule=[
                        StructureMapGroupRule(
                            source=[
                                StructureMapGroupRuleSource(
                                    context="a",
                                    element="subfieldA",
                                    variable="aa",
                                )
                            ],
                            target=[
                                StructureMapGroupRuleTarget(
                                    context="tgt",
                                    element="fieldA",
                                    transform="copy",
                                    parameter=[
                                        StructureMapGroupRuleTargetParameter(
                                            valueId="aa"
                                        )
                                    ],
                                )
                            ],
                        )
                    ],
                ),
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.fieldA as a -> tgt.fieldB as b then {a -> b.subfieldB = a;};}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            variable="a",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="fieldB",
                            variable="b",
                        )
                    ],
                    rule=[
                        StructureMapGroupRule(
                            source=[
                                StructureMapGroupRuleSource(
                                    context="a",
                                )
                            ],
                            target=[
                                StructureMapGroupRuleTarget(
                                    context="b",
                                    element="subfieldB",
                                    transform="copy",
                                    parameter=[
                                        StructureMapGroupRuleTargetParameter(
                                            valueId="a"
                                        )
                                    ],
                                )
                            ],
                        )
                    ],
                ),
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.fieldA as a -> tgt.fieldB.subfieldB = a;}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            variable="a",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="fieldB",
                            variable="-fieldB-",
                        )
                    ],
                    rule=[
                        StructureMapGroupRule(
                            source=[
                                StructureMapGroupRuleSource(
                                    context="a",
                                )
                            ],
                            target=[
                                StructureMapGroupRuleTarget(
                                    context="-fieldB-",
                                    element="subfieldB",
                                    transform="copy",
                                    parameter=[
                                        StructureMapGroupRuleTargetParameter(
                                            valueId="a"
                                        )
                                    ],
                                )
                            ],
                        )
                    ],
                ),
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.fieldA as a -> tgt.fieldB.subfieldB.descendantB = a;}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            variable="a",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="fieldB",
                            variable="-fieldB-",
                        )
                    ],
                    rule=[
                        StructureMapGroupRule(
                            source=[
                                StructureMapGroupRuleSource(
                                    context="a",
                                )
                            ],
                            target=[
                                StructureMapGroupRuleTarget(
                                    context="-fieldB-",
                                    element="subfieldB",
                                    variable="-subfieldB-",
                                )
                            ],
                            rule=[
                                StructureMapGroupRule(
                                    source=[
                                        StructureMapGroupRuleSource(
                                            context="a",
                                        )
                                    ],
                                    target=[
                                        StructureMapGroupRuleTarget(
                                            context="-subfieldB-",
                                            element="descendantB",
                                            transform="copy",
                                            parameter=[
                                                StructureMapGroupRuleTargetParameter(
                                                    valueId="a"
                                                )
                                            ],
                                        )
                                    ],
                                )
                            ],
                        )
                    ],
                ),
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.fieldA -> tgt.fieldB.subfieldB;}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="fieldA",
                            variable="-fieldA-",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="fieldB",
                            variable="-fieldB-",
                        )
                    ],
                    rule=[
                        StructureMapGroupRule(
                            source=[
                                StructureMapGroupRuleSource(
                                    context="-fieldA-",
                                )
                            ],
                            target=[
                                StructureMapGroupRuleTarget(
                                    context="-fieldB-",
                                    element="subfieldB",
                                    variable="-subfieldB-",
                                )
                            ],
                            dependent=[
                                StructureMapGroupRuleDependent(
                                    name="-DefaultMappingGroup-",
                                    parameter=[
                                        StructureMapGroupRuleDependentParameter(
                                            valueId="-fieldA-"
                                        ),
                                        StructureMapGroupRuleDependentParameter(
                                            valueId="-subfieldB-"
                                        ),
                                    ],
                                )
                            ],
                        )
                    ],
                ),
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt) extends baseGroup <<types>> {}""",
        construct_structure_map(
            group=[
                StructureMapGroup(
                    name="mapExample",
                    input=[
                        StructureMapGroupInput(name="src", mode="source"),
                        StructureMapGroupInput(name="tgt", mode="target"),
                    ],
                    rule=None,
                    extends="baseGroup",
                    typeMode="types",
                )
            ]
        ),
    ),
    (
        """
        // Just a comment
        group mapExample(source src, target tgt){
            src.field -> tgt.field = create('TestResource') as tr;
        }""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(context="src", element="field"),
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="field",
                            transform="create",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(
                                    valueString="TestResource"
                                )
                            ],
                            variable="tr",
                        )
                    ],
                )
            ],
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.field as f where(f = 10) -> tgt.field = f;}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="field",
                            condition="f = 10",
                            variable="f",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="field",
                            transform="copy",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(valueId="f")
                            ],
                        )
                    ],
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.field as f where(f > 10) -> tgt.field = f;}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="field",
                            condition="f > 10",
                            variable="f",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="field",
                            transform="copy",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(valueId="f")
                            ],
                        )
                    ],
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.field as sf 1..1 check(sf != null) -> tgt.field = copy(sf);}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="field",
                            variable="sf",
                            min=1,
                            max="1",
                            check="sf != null",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="field",
                            transform="copy",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(valueId="sf")
                            ],
                        )
                    ],
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.field as sf -> tgt.field = truncate(sf, 5);}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="field",
                            variable="sf",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="field",
                            transform="truncate",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(valueId="sf"),
                                StructureMapGroupRuleTargetParameter(valueInteger=5),
                            ],
                        )
                    ],
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.field as sf -> tgt.field = concatenate(sf, '-suffix');}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="field",
                            variable="sf",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="field",
                            transform="concatenate",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(valueId="sf"),
                                StructureMapGroupRuleTargetParameter(
                                    valueString="-suffix"
                                ),
                            ],
                        )
                    ],
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.a as sf -> tgt.b = evaluate(sf, '$this.a2 or $this.a3');}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="a",
                            variable="sf",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="b",
                            transform="evaluate",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(valueId="sf"),
                                StructureMapGroupRuleTargetParameter(
                                    valueString="$this.a2 or $this.a3"
                                ),
                            ],
                        )
                    ],
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.a as sf -> tgt.b = (a2 or a3);}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="a",
                            variable="sf",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="b",
                            transform="evaluate",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(
                                    valueString="a2 or a3"
                                ),
                            ],
                        )
                    ],
                )
            ]
        ),
    ),
    (
        """group mapExample(source src, target tgt){src.field as sf -> tgt.field = evaluate('someExpr(sf)');}""",
        add_rules_to_basic_map(
            rules=[
                StructureMapGroupRule(
                    source=[
                        StructureMapGroupRuleSource(
                            context="src",
                            element="field",
                            variable="sf",
                        )
                    ],
                    target=[
                        StructureMapGroupRuleTarget(
                            context="tgt",
                            element="field",
                            transform="evaluate",
                            parameter=[
                                StructureMapGroupRuleTargetParameter(
                                    valueString="someExpr(sf)"
                                ),
                            ],
                        )
                    ],
                )
            ]
        ),
    ),
)


@pytest.mark.parametrize("string, expected_object", parser_test_cases)
def test_parser(parser, map_init, string, expected_object):
    parsed_map = parser.parse(map_init + string).model_dump(
        exclude=("text", "status", "meta")
    )
    expected_map = expected_object.model_dump(exclude=("text", "status", "meta"))
    if parsed_map != expected_map:
        print("\nParsed:\n---------------------------")
        pprint(parsed_map)
        print("\nExpected:\n---------------------------")
        pprint(expected_map)
    assert parsed_map == expected_map


@pytest.mark.parametrize(
    "s1,s2,s3,s4,s5",
    [
        ("map", "uses", "imports", "let", "group"),
        ("uses", "imports", "let", "group", "map"),
        ("imports", "let", "group", "map", "uses"),
        ("let", "group", "map", "uses", "imports"),
        ("group", "map", "uses", "imports", "let"),
    ],
)
def test_parser_declarations_ordering(parser, s1, s2, s3, s4, s5):
    statements = {
        "map": "map 'http://example.org' = 'ExampleMap'",
        "uses": "uses 'http://example.org/target' as target",
        "imports": "imports 'http://example.org/import'",
        "let": "let testconst = 'foo';",
        "group": "group mapExample(source src, target tgt){}",
    }
    parsed_map = parser.parse(
        "\n".join(statements[stmt] for stmt in (s1, s2, s3, s4, s5))
    ).model_dump(exclude=("text", "status", "meta"))
    expected_map = construct_structure_map(
        const=[
            StructureMapConst(name="testconst", value="'foo'"),
        ],
        import_=["http://example.org/import"],
        structure=[
            StructureMapStructure(url="http://example.org/target", mode="target"),
        ],
        group=[
            StructureMapGroup(
                name="mapExample",
                input=[
                    StructureMapGroupInput(name="src", mode="source"),
                    StructureMapGroupInput(name="tgt", mode="target"),
                ],
                rule=None,
            )
        ],
    ).model_dump(exclude=("text", "status", "meta"))
    if parsed_map != expected_map:
        print("\nParsed:\n---------------------------")
        pprint(parsed_map)
        print("\nExpected:\n---------------------------")
        pprint(expected_map)
    assert parsed_map == expected_map


EXAMPLES_DIRECTORY = "tests/unit/fixtures/fhir-mapping-language/R5"
directories = (
    ("tutorial1"),
    ("tutorial2"),
    ("tutorial3"),
    ("tutorial4a"),
    ("tutorial4b"),
    ("tutorial4c"),
    ("tutorial5"),
    ("tutorial6a"),
    ("tutorial6b"),
    ("tutorial6c"),
    ("tutorial6d"),
    ("tutorial7a"),
    ("tutorial7b"),
    ("tutorial8"),
    ("tutorial9"),
    ("tutorial10"),
    ("tutorial11"),
    ("tutorial12"),
    ("tutorial13"),
)


@pytest.mark.filterwarnings("ignore:.*Pydantic serializer warnings.*")
@pytest.mark.filterwarnings("ignore:.*dom-6.*")
@pytest.mark.parametrize("directory", directories)
def test_parser_integration(directory, r4b_parser):
    with open(
        os.path.join(
            os.path.abspath(EXAMPLES_DIRECTORY), directory, directory + ".map"
        ),
        encoding="utf8",
    ) as file:
        map_script = file.read()
    with open(
        os.path.join(
            os.path.abspath(EXAMPLES_DIRECTORY), directory, directory + ".json"
        ),
        encoding="utf8",
    ) as file:
        expected_StructureMap = json.load(file)

    parsed_map = r4b_parser.parse(map_script).model_dump(
        exclude=("text", "status", "meta")
    )
    expected_map = R4B_StructureMap.model_validate(expected_StructureMap).model_dump(
        exclude=("text", "status", "meta")
    )
    if parsed_map != expected_map:
        print("\nParsed:\n---------------------------")
        pprint(parsed_map)
        print("\nExpected:\n---------------------------")
        pprint(expected_map)
    assert parsed_map == expected_map
