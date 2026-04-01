nextflow.enable.dsl=2

workflow {

    SAYHELLO()
    SAYHI()
    GREET()
}


// ---------------- PROCESSES ----------------

process SAYHELLO {

    publishDir "outputs/SAYHELLO", mode: 'copy'

    output:
    path "hello.txt"

    script:
    """
    echo "hello" > hello.txt
    """
}


process SAYHI {

    publishDir "outputs/SAYHI", mode: 'copy'

    output:
    path "hi.txt"

    script:
    """
    echo "hi" > hi.txt
    """
}


process GREET {

    publishDir "outputs/GREET", mode: 'copy'

    output:
    path "greet.txt"

    script:
    """
    echo "Good Morning" > greet.txt
    """
}