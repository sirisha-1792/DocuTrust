from langgraph.graph import StateGraph


def retrieve(state):

    return state


def grade(state):

    return state


def generate(state):

    return state



workflow=StateGraph(dict)


workflow.add_node(
"retrieve",
retrieve
)


workflow.add_node(
"grade",
grade
)


workflow.add_node(
"generate",
generate
)


workflow.set_entry_point(
"retrieve"
)


workflow.add_edge(
"retrieve",
"grade"
)


workflow.add_edge(
"grade",
"generate"
)


app=workflow.compile()