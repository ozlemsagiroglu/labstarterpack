#!/usr/bin/env nextflow
/*
 * Arıkan Lab starter pack — oyuncak Nextflow pipeline'ı / toy Nextflow pipeline
 *
 * Her FASTQ dosyası için en az --min_len uzunluğundaki okumaları sayar,
 * sonra tüm sayımları tek bir tabloda birleştirir.
 * Counts reads that are at least --min_len long in every FASTQ file,
 * then merges all counts into one table.
 *
 * Çalıştırma / run:
 *   nextflow run workflows/count_reads.nf --reads 'data/16s/reads/*_R1.fastq.gz' --min_len 200
 */

params.reads   = "data/16s/reads/*_R1.fastq.gz"
params.min_len = 0
params.outdir  = "results"

process COUNT_READS {
    tag "${sample}"
    cpus 1
    memory '500 MB'

    input:
    tuple val(sample), path(fastq)

    output:
    path "${sample}.count.tsv"

    script:
    """
    n=\$(zcat ${fastq} | awk -v m=${params.min_len} 'NR % 4 == 2 && length(\$0) >= m' | wc -l)
    printf "%s\\t%s\\n" "${sample}" "\$n" > ${sample}.count.tsv
    """
}

process SUMMARY {
    publishDir params.outdir, mode: 'copy'

    input:
    path counts

    output:
    path "read_counts.tsv"

    script:
    """
    printf "sample\\treads_min_len_${params.min_len}\\n" > read_counts.tsv
    cat ${counts} | sort -k1,1 >> read_counts.tsv
    awk 'NR > 1 { s += \$2 } END { printf "TOTAL\\t%d\\n", s }' read_counts.tsv >> read_counts.tsv
    """
}

workflow {
    reads_ch = channel
        .fromPath(params.reads, checkIfExists: true)
        .map { f -> tuple(f.name.replaceAll(/_R[12]\.fastq\.gz$/, ''), f) }

    COUNT_READS(reads_ch)
    SUMMARY(COUNT_READS.out.collect())
}
