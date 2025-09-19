import React, { useState, useEffect } from "react";

interface ClaimPdfPreviewProps {
  claimId?: number | null;
  previewKey: number;
  apiBaseUrl: string;
}

const ClaimPdfPreview: React.FC<ClaimPdfPreviewProps> = ({
  claimId,
  previewKey,
  apiBaseUrl,
}) => {
  const [resolvedClaimNumber, setResolvedClaimNumber] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!claimId) return;

    const controller = new AbortController();

    const fetchClaimNumber = async () => {
      try {
        const response = await fetch(
          apiBaseUrl + "/claims/claim-number/" + claimId,
          { signal: controller.signal }
        );

        if (!response.ok) {
          setError("Failed to fetch claim number");
          return;
        }

        const data = await response.json();
        setResolvedClaimNumber(data.claim_number);
        setError(null);
      } catch (err) {
        if ((err as any).name !== "AbortError") {
          console.error("Error fetching claim number:", err);
          setError("Error fetching claim number");
        }
      }
    };

    fetchClaimNumber();

    return () => controller.abort();
  }, [claimId, apiBaseUrl]);

  if (error) {
    return <p className="text-red-500">{error}</p>;
  }

  if (!resolvedClaimNumber) {
    return <p>Loading PDF preview...</p>;
  }

  const previewUrl = `${apiBaseUrl}/forms/preview-pdf/${resolvedClaimNumber}?key=${previewKey}`;

  return (
    <iframe
      src={previewUrl}
      key={previewKey}
      title={`Claim PDF Preview for claim ${resolvedClaimNumber}`}
      aria-label={`PDF Preview for claim ${resolvedClaimNumber}`}
      width="100%"
      height="600px"
      className="border rounded"
    />
  );
};

export default ClaimPdfPreview;
